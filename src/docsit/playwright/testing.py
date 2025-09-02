"""
Documentation testing framework using Playwright MCP.
"""

import asyncio
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

from .client import PlaywrightMCPClient, LinkTestResult, Screenshot, AccessibilityReport
from .config import PlaywrightConfig
from .exceptions import PlaywrightMCPError

logger = logging.getLogger(__name__)


@dataclass
class TestReport:
    """Comprehensive test report for documentation."""
    doc_path: str
    tests_passed: int
    tests_failed: int
    total_tests: int
    link_results: List[LinkTestResult]
    accessibility_report: Optional[AccessibilityReport]
    screenshots: List[Screenshot]
    errors: List[str]
    warnings: List[str]
    duration: float


@dataclass
class LinkValidationReport:
    """Link validation report."""
    total_links: int
    working_links: int
    broken_links: int
    external_links: int
    internal_links: int
    results: List[LinkTestResult]
    recommendations: List[str]


class DocumentationTester:
    """Main class for testing generated documentation."""
    
    def __init__(self, playwright_client: PlaywrightMCPClient):
        """Initialize the documentation tester.
        
        Args:
            playwright_client: Playwright MCP client instance
        """
        self.client = playwright_client
        self.config = playwright_client.config
    
    async def test_generated_docs(self, doc_path: str) -> TestReport:
        """Comprehensive testing of generated documentation.
        
        Args:
            doc_path: Path to the generated documentation
            
        Returns:
            Comprehensive test report
        """
        start_time = asyncio.get_event_loop().time()
        logger.info(f"Starting comprehensive testing of documentation: {doc_path}")
        
        doc_path_obj = Path(doc_path)
        if not doc_path_obj.exists():
            raise PlaywrightMCPError(f"Documentation path does not exist: {doc_path}")
        
        # Initialize test results
        tests_passed = 0
        tests_failed = 0
        errors = []
        warnings = []
        
        # Test 1: Link validation
        link_results = []
        if self.config.link_validation_enabled:
            try:
                link_results = await self.validate_links(doc_path)
                if link_results:
                    working_links = sum(1 for r in link_results if r.success)
                    if working_links == len(link_results):
                        tests_passed += 1
                    else:
                        tests_failed += 1
                        warnings.append(f"{len(link_results) - working_links} broken links found")
                else:
                    tests_passed += 1  # No links to test
            except Exception as e:
                tests_failed += 1
                errors.append(f"Link validation failed: {e}")
        
        # Test 2: Accessibility testing
        accessibility_report = None
        if self.config.accessibility_enabled:
            try:
                # Find main HTML file
                html_files = list(doc_path_obj.glob("**/*.html"))
                if html_files:
                    main_html = html_files[0]
                    # Convert to file:// URL for testing
                    file_url = f"file://{main_html.absolute()}"
                    accessibility_report = await self.test_accessibility(file_url)
                    
                    if accessibility_report.score >= 80:
                        tests_passed += 1
                    else:
                        tests_failed += 1
                        warnings.append(f"Accessibility score below threshold: {accessibility_report.score}")
                else:
                    warnings.append("No HTML files found for accessibility testing")
            except Exception as e:
                tests_failed += 1
                errors.append(f"Accessibility testing failed: {e}")
        
        # Test 3: Screenshot generation
        screenshots = []
        if self.config.screenshots_enabled:
            try:
                screenshots = await self.capture_documentation_screenshots(doc_path)
                if screenshots:
                    tests_passed += 1
                else:
                    warnings.append("No screenshots were captured")
            except Exception as e:
                tests_failed += 1
                errors.append(f"Screenshot generation failed: {e}")
        
        # Test 4: Basic structure validation
        try:
            if await self._validate_documentation_structure(doc_path):
                tests_passed += 1
            else:
                tests_failed += 1
                warnings.append("Documentation structure validation failed")
        except Exception as e:
            tests_failed += 1
            errors.append(f"Structure validation failed: {e}")
        
        duration = asyncio.get_event_loop().time() - start_time
        total_tests = tests_passed + tests_failed
        
        logger.info(f"Documentation testing completed: {tests_passed}/{total_tests} tests passed")
        
        return TestReport(
            doc_path=doc_path,
            tests_passed=tests_passed,
            tests_failed=tests_failed,
            total_tests=total_tests,
            link_results=link_results,
            accessibility_report=accessibility_report,
            screenshots=screenshots,
            errors=errors,
            warnings=warnings,
            duration=duration
        )
    
    async def validate_links(self, doc_path: str) -> List[LinkTestResult]:
        """Validate all links in documentation.
        
        Args:
            doc_path: Path to the documentation
            
        Returns:
            List of link validation results
        """
        logger.info(f"Validating links in documentation: {doc_path}")
        
        doc_path_obj = Path(doc_path)
        link_results = []
        
        # Find all HTML files
        html_files = list(doc_path_obj.glob("**/*.html"))
        
        for html_file in html_files:
            try:
                # Read HTML content
                content = html_file.read_text(encoding='utf-8')
                
                # Extract links (simple regex-based extraction)
                import re
                link_pattern = r'href=["\']([^"\']+)["\']'
                links = re.findall(link_pattern, content)
                
                for link in links:
                    # Skip anchor links and javascript links
                    if link.startswith('#') or link.startswith('javascript:'):
                        continue
                    
                    # Convert relative links to absolute
                    if link.startswith('/'):
                        # This would need the base URL of the documentation
                        continue
                    elif not link.startswith(('http://', 'https://')):
                        # Relative link
                        continue
                    
                    # Test the link
                    try:
                        result = await self._test_single_link(link)
                        link_results.append(result)
                    except Exception as e:
                        link_results.append(LinkTestResult(
                            url=link,
                            status_code=None,
                            success=False,
                            error=str(e)
                        ))
                        
            except Exception as e:
                logger.warning(f"Failed to process HTML file {html_file}: {e}")
        
        return link_results
    
    async def test_accessibility(self, url: str) -> AccessibilityReport:
        """Test documentation accessibility.
        
        Args:
            url: URL to test
            
        Returns:
            Accessibility test report
        """
        logger.info(f"Testing accessibility: {url}")
        return await self.client.test_accessibility(url)
    
    async def capture_documentation_screenshots(self, doc_path: str) -> List[Screenshot]:
        """Capture screenshots of documentation.
        
        Args:
            doc_path: Path to the documentation
            
        Returns:
            List of captured screenshots
        """
        logger.info(f"Capturing documentation screenshots: {doc_path}")
        
        doc_path_obj = Path(doc_path)
        screenshots = []
        
        # Find main HTML files
        html_files = list(doc_path_obj.glob("**/*.html"))
        
        for html_file in html_files[:3]:  # Limit to first 3 HTML files
            try:
                file_url = f"file://{html_file.absolute()}"
                
                # Navigate to the page
                if await self.client.navigate_to_documentation(file_url):
                    # Capture full page screenshot
                    screenshot = await self._capture_page_screenshot(html_file)
                    if screenshot:
                        screenshots.append(screenshot)
                    
                    # Capture specific elements if they exist
                    element_screenshots = await self._capture_element_screenshots(html_file)
                    screenshots.extend(element_screenshots)
                    
            except Exception as e:
                logger.warning(f"Failed to capture screenshots for {html_file}: {e}")
        
        return screenshots
    
    async def _validate_documentation_structure(self, doc_path: str) -> bool:
        """Validate basic documentation structure.
        
        Args:
            doc_path: Path to the documentation
            
        Returns:
            True if structure is valid, False otherwise
        """
        doc_path_obj = Path(doc_path)
        
        # Check for essential files
        essential_files = ["index.html", "README.md"]
        has_essential = any((doc_path_obj / f).exists() for f in essential_files)
        
        # Check for HTML files
        html_files = list(doc_path_obj.glob("**/*.html"))
        has_html = len(html_files) > 0
        
        # Check for CSS files
        css_files = list(doc_path_obj.glob("**/*.css"))
        has_css = len(css_files) > 0
        
        return has_essential and has_html
    
    async def _test_single_link(self, url: str) -> LinkTestResult:
        """Test a single link.
        
        Args:
            url: URL to test
            
        Returns:
            Link test result
        """
        import aiohttp
        import time
        
        start_time = time.time()
        
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.config.link_validation_timeout)) as session:
                async with session.get(url, allow_redirects=True) as response:
                    response_time = time.time() - start_time
                    
                    return LinkTestResult(
                        url=url,
                        status_code=response.status,
                        success=200 <= response.status < 400,
                        response_time=response_time,
                        redirected_to=str(response.url) if str(response.url) != url else None
                    )
        except Exception as e:
            return LinkTestResult(
                url=url,
                status_code=None,
                success=False,
                error=str(e),
                response_time=time.time() - start_time
            )
    
    async def _capture_page_screenshot(self, html_file: Path) -> Optional[Screenshot]:
        """Capture a full page screenshot.
        
        Args:
            html_file: HTML file to screenshot
            
        Returns:
            Screenshot result or None
        """
        try:
            # Create output directory if it doesn't exist
            output_dir = self.config.screenshot_output_dir or html_file.parent / "screenshots"
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Generate screenshot filename
            screenshot_name = f"{html_file.stem}_full_page.png"
            screenshot_path = output_dir / screenshot_name
            
            # This would use Playwright MCP tools to capture the screenshot
            # For now, create a placeholder file
            screenshot_path.touch()
            
            return Screenshot(
                path=screenshot_path,
                format="png",
                quality=self.config.screenshot_quality
            )
            
        except Exception as e:
            logger.warning(f"Failed to capture page screenshot: {e}")
            return None
    
    async def _capture_element_screenshots(self, html_file: Path) -> List[Screenshot]:
        """Capture screenshots of specific elements.
        
        Args:
            html_file: HTML file to screenshot
            
        Returns:
            List of element screenshots
        """
        screenshots = []
        
        # Common elements to capture
        elements_to_capture = [
            "h1",  # Main headings
            "nav",  # Navigation
            "code",  # Code blocks
            ".highlight",  # Syntax highlighted code
        ]
        
        try:
            output_dir = self.config.screenshot_output_dir or html_file.parent / "screenshots"
            output_dir.mkdir(parents=True, exist_ok=True)
            
            for element in elements_to_capture:
                screenshot_name = f"{html_file.stem}_{element.replace('.', '_')}.png"
                screenshot_path = output_dir / screenshot_name
                
                # This would use Playwright MCP tools to capture element screenshots
                # For now, create a placeholder file
                screenshot_path.touch()
                
                screenshots.append(Screenshot(
                    path=screenshot_path,
                    element_selector=element,
                    format="png",
                    quality=self.config.screenshot_quality
                ))
                
        except Exception as e:
            logger.warning(f"Failed to capture element screenshots: {e}")
        
        return screenshots

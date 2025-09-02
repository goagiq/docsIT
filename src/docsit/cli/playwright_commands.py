"""
CLI commands for Playwright MCP integration.
"""

import asyncio
import json
import logging
from pathlib import Path
from typing import Optional

import click
from click.testing import CliRunner

from ..playwright import PlaywrightMCPClient, DocumentationTester, PlaywrightConfig
from ..playwright.exceptions import PlaywrightMCPNotAvailableError

logger = logging.getLogger(__name__)


@click.group()
def playwright():
    """Playwright MCP integration commands for documentation testing."""
    pass


@playwright.command()
@click.option('--path', '-p', required=True, help='Path to generated documentation')
@click.option('--output', '-o', help='Output directory for test results')
@click.option('--config', '-c', help='Path to Playwright configuration file')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output')
def test_docs(path: str, output: Optional[str], config: Optional[str], verbose: bool):
    """Test generated documentation with Playwright MCP."""
    if verbose:
        logging.basicConfig(level=logging.INFO)
    
    try:
        # Load configuration
        playwright_config = PlaywrightConfig()
        if config and Path(config).exists():
            with open(config, 'r') as f:
                config_dict = json.load(f)
                if 'playwright' in config_dict:
                    playwright_config = PlaywrightConfig.from_dict(config_dict['playwright'])
        
        # Set output directory
        if output:
            playwright_config.output_dir = Path(output)
        
        # Run tests
        asyncio.run(_run_documentation_tests(path, playwright_config))
        
    except PlaywrightMCPNotAvailableError as e:
        click.echo(f"❌ Playwright MCP not available: {e}", err=True)
        click.echo("💡 Install it with: npm install -g @playwright/mcp", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"❌ Error testing documentation: {e}", err=True)
        raise click.Abort()


@playwright.command()
@click.option('--path', '-p', required=True, help='Path to generated documentation')
@click.option('--external', is_flag=True, help='Test external links')
@click.option('--internal', is_flag=True, help='Test internal links')
@click.option('--timeout', '-t', default=30, help='Timeout for link validation (seconds)')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output')
def validate_links(path: str, external: bool, internal: bool, timeout: int, verbose: bool):
    """Validate all links in generated documentation."""
    if verbose:
        logging.basicConfig(level=logging.INFO)
    
    try:
        # Create configuration
        playwright_config = PlaywrightConfig()
        playwright_config.link_validation_enabled = True
        playwright_config.link_validation_timeout = timeout
        playwright_config.check_external_links = external
        playwright_config.check_internal_links = internal
        
        # Run link validation
        asyncio.run(_run_link_validation(path, playwright_config))
        
    except PlaywrightMCPNotAvailableError as e:
        click.echo(f"❌ Playwright MCP not available: {e}", err=True)
        click.echo("💡 Install it with: npm install -g @playwright/mcp", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"❌ Error validating links: {e}", err=True)
        raise click.Abort()


@playwright.command()
@click.option('--path', '-p', required=True, help='Path to generated documentation')
@click.option('--output', '-o', help='Output directory for screenshots')
@click.option('--format', '-f', default='png', help='Screenshot format (png, webp)')
@click.option('--quality', '-q', default=90, help='Screenshot quality (1-100)')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output')
def capture_screenshots(path: str, output: Optional[str], format: str, quality: int, verbose: bool):
    """Capture screenshots of generated documentation."""
    if verbose:
        logging.basicConfig(level=logging.INFO)
    
    try:
        # Create configuration
        playwright_config = PlaywrightConfig()
        playwright_config.screenshots_enabled = True
        playwright_config.screenshot_formats = [format]
        playwright_config.screenshot_quality = quality
        
        if output:
            playwright_config.screenshot_output_dir = Path(output)
        
        # Run screenshot capture
        asyncio.run(_run_screenshot_capture(path, playwright_config))
        
    except PlaywrightMCPNotAvailableError as e:
        click.echo(f"❌ Playwright MCP not available: {e}", err=True)
        click.echo("💡 Install it with: npm install -g @playwright/mcp", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"❌ Error capturing screenshots: {e}", err=True)
        raise click.Abort()


@playwright.command()
@click.option('--path', '-p', required=True, help='Path to generated documentation')
@click.option('--standards', '-s', default='WCAG2.1', help='Accessibility standards to test')
@click.option('--threshold', '-t', default=80, help='Minimum accessibility score threshold')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output')
def test_accessibility(path: str, standards: str, threshold: int, verbose: bool):
    """Test accessibility of generated documentation."""
    if verbose:
        logging.basicConfig(level=logging.INFO)
    
    try:
        # Create configuration
        playwright_config = PlaywrightConfig()
        playwright_config.accessibility_enabled = True
        playwright_config.accessibility_standards = standards.split(',')
        
        # Run accessibility tests
        asyncio.run(_run_accessibility_tests(path, playwright_config, threshold))
        
    except PlaywrightMCPNotAvailableError as e:
        click.echo(f"❌ Playwright MCP not available: {e}", err=True)
        click.echo("💡 Install it with: npm install -g @playwright/mcp", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"❌ Error testing accessibility: {e}", err=True)
        raise click.Abort()


@playwright.command()
@click.option('--url', '-u', required=True, help='URL of deployed documentation')
@click.option('--platform', '-p', help='Deployment platform (github-pages, gitlab-pages)')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output')
def test_deployment(url: str, platform: Optional[str], verbose: bool):
    """Test deployment of documentation."""
    if verbose:
        logging.basicConfig(level=logging.INFO)
    
    try:
        # Create configuration
        playwright_config = PlaywrightConfig()
        
        # Run deployment tests
        asyncio.run(_run_deployment_tests(url, platform, playwright_config))
        
    except PlaywrightMCPNotAvailableError as e:
        click.echo(f"❌ Playwright MCP not available: {e}", err=True)
        click.echo("💡 Install it with: npm install -g @playwright/mcp", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"❌ Error testing deployment: {e}", err=True)
        raise click.Abort()


@playwright.command()
@click.option('--path', '-p', required=True, help='Path to generated documentation')
@click.option('--output', '-o', help='Output directory for interactive examples')
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose output')
def create_interactive_examples(path: str, output: Optional[str], verbose: bool):
    """Create interactive examples for documentation."""
    if verbose:
        logging.basicConfig(level=logging.INFO)
    
    try:
        # Create configuration
        playwright_config = PlaywrightConfig()
        
        # Run interactive example creation
        asyncio.run(_create_interactive_examples(path, output, playwright_config))
        
    except PlaywrightMCPNotAvailableError as e:
        click.echo(f"❌ Playwright MCP not available: {e}", err=True)
        click.echo("💡 Install it with: npm install -g @playwright/mcp", err=True)
        raise click.Abort()
    except Exception as e:
        click.echo(f"❌ Error creating interactive examples: {e}", err=True)
        raise click.Abort()


async def _run_documentation_tests(path: str, config: PlaywrightConfig):
    """Run comprehensive documentation tests."""
    click.echo(f"🧪 Testing documentation: {path}")
    
    client = PlaywrightMCPClient(config)
    
    try:
        # Connect to Playwright MCP
        if not await client.connect():
            click.echo("❌ Failed to connect to Playwright MCP server")
            return
        
        # Create tester
        tester = DocumentationTester(client)
        
        # Run tests
        report = await tester.test_generated_docs(path)
        
        # Display results
        _display_test_report(report)
        
    finally:
        await client.disconnect()


async def _run_link_validation(path: str, config: PlaywrightConfig):
    """Run link validation tests."""
    click.echo(f"🔗 Validating links in: {path}")
    
    client = PlaywrightMCPClient(config)
    
    try:
        # Connect to Playwright MCP
        if not await client.connect():
            click.echo("❌ Failed to connect to Playwright MCP server")
            return
        
        # Create tester
        tester = DocumentationTester(client)
        
        # Run link validation
        link_results = await tester.validate_links(path)
        
        # Display results
        _display_link_validation_results(link_results)
        
    finally:
        await client.disconnect()


async def _run_screenshot_capture(path: str, config: PlaywrightConfig):
    """Run screenshot capture."""
    click.echo(f"📸 Capturing screenshots of: {path}")
    
    client = PlaywrightMCPClient(config)
    
    try:
        # Connect to Playwright MCP
        if not await client.connect():
            click.echo("❌ Failed to connect to Playwright MCP server")
            return
        
        # Create tester
        tester = DocumentationTester(client)
        
        # Run screenshot capture
        screenshots = await tester.capture_documentation_screenshots(path)
        
        # Display results
        _display_screenshot_results(screenshots)
        
    finally:
        await client.disconnect()


async def _run_accessibility_tests(path: str, config: PlaywrightConfig, threshold: int):
    """Run accessibility tests."""
    click.echo(f"♿ Testing accessibility of: {path}")
    
    client = PlaywrightMCPClient(config)
    
    try:
        # Connect to Playwright MCP
        if not await client.connect():
            click.echo("❌ Failed to connect to Playwright MCP server")
            return
        
        # Create tester
        tester = DocumentationTester(client)
        
        # Find main HTML file
        doc_path_obj = Path(path)
        html_files = list(doc_path_obj.glob("**/*.html"))
        
        if not html_files:
            click.echo("❌ No HTML files found for accessibility testing")
            return
        
        # Test first HTML file
        main_html = html_files[0]
        file_url = f"file://{main_html.absolute()}"
        
        accessibility_report = await tester.test_accessibility(file_url)
        
        # Display results
        _display_accessibility_results(accessibility_report, threshold)
        
    finally:
        await client.disconnect()


async def _run_deployment_tests(url: str, platform: Optional[str], config: PlaywrightConfig):
    """Run deployment tests."""
    click.echo(f"🚀 Testing deployment: {url}")
    
    client = PlaywrightMCPClient(config)
    
    try:
        # Connect to Playwright MCP
        if not await client.connect():
            click.echo("❌ Failed to connect to Playwright MCP server")
            return
        
        # Navigate to the URL
        if await client.navigate_to_documentation(url):
            click.echo("✅ Successfully navigated to deployed documentation")
            
            # Test links
            link_results = await client.test_documentation_links(url)
            working_links = sum(1 for r in link_results if r.success)
            total_links = len(link_results)
            
            click.echo(f"🔗 Link validation: {working_links}/{total_links} links working")
            
            # Test accessibility
            accessibility_report = await client.test_accessibility(url)
            click.echo(f"♿ Accessibility score: {accessibility_report.score:.1f}%")
            
        else:
            click.echo("❌ Failed to navigate to deployed documentation")
        
    finally:
        await client.disconnect()


async def _create_interactive_examples(path: str, output: Optional[str], config: PlaywrightConfig):
    """Create interactive examples."""
    click.echo(f"🎮 Creating interactive examples for: {path}")
    
    # This would implement interactive example creation
    # For now, just show a placeholder message
    click.echo("💡 Interactive example creation is not yet implemented")
    click.echo("   This feature will create runnable code examples")
    click.echo("   with interactive parameter modification")


def _display_test_report(report):
    """Display comprehensive test report."""
    click.echo("\n📊 Test Report")
    click.echo("=" * 50)
    click.echo(f"Documentation: {report.doc_path}")
    click.echo(f"Tests Passed: {report.tests_passed}/{report.total_tests}")
    click.echo(f"Duration: {report.duration:.2f}s")
    
    if report.errors:
        click.echo("\n❌ Errors:")
        for error in report.errors:
            click.echo(f"  • {error}")
    
    if report.warnings:
        click.echo("\n⚠️  Warnings:")
        for warning in report.warnings:
            click.echo(f"  • {warning}")
    
    if report.link_results:
        working_links = sum(1 for r in report.link_results if r.success)
        click.echo(f"\n🔗 Links: {working_links}/{len(report.link_results)} working")
    
    if report.accessibility_report:
        click.echo(f"\n♿ Accessibility: {report.accessibility_report.score:.1f}%")
    
    if report.screenshots:
        click.echo(f"\n📸 Screenshots: {len(report.screenshots)} captured")


def _display_link_validation_results(link_results):
    """Display link validation results."""
    if not link_results:
        click.echo("ℹ️  No links found to validate")
        return
    
    working_links = sum(1 for r in link_results if r.success)
    total_links = len(link_results)
    
    click.echo(f"\n🔗 Link Validation Results")
    click.echo("=" * 30)
    click.echo(f"Total Links: {total_links}")
    click.echo(f"Working: {working_links}")
    click.echo(f"Broken: {total_links - working_links}")
    
    if total_links - working_links > 0:
        click.echo("\n❌ Broken Links:")
        for result in link_results:
            if not result.success:
                click.echo(f"  • {result.url} - {result.error or 'Unknown error'}")


def _display_screenshot_results(screenshots):
    """Display screenshot capture results."""
    if not screenshots:
        click.echo("ℹ️  No screenshots captured")
        return
    
    click.echo(f"\n📸 Screenshot Results")
    click.echo("=" * 25)
    click.echo(f"Screenshots Captured: {len(screenshots)}")
    
    for screenshot in screenshots:
        click.echo(f"  • {screenshot.path}")
        if screenshot.element_selector:
            click.echo(f"    Element: {screenshot.element_selector}")


def _display_accessibility_results(report, threshold: int):
    """Display accessibility test results."""
    click.echo(f"\n♿ Accessibility Results")
    click.echo("=" * 30)
    click.echo(f"URL: {report.url}")
    click.echo(f"Score: {report.score:.1f}%")
    click.echo(f"Threshold: {threshold}%")
    
    if report.score >= threshold:
        click.echo("✅ Accessibility score meets threshold")
    else:
        click.echo("❌ Accessibility score below threshold")
    
    if report.violations:
        click.echo(f"\n❌ Violations ({len(report.violations)}):")
        for violation in report.violations[:5]:  # Show first 5
            click.echo(f"  • {violation.get('description', 'Unknown violation')}")
    
    if report.passes:
        click.echo(f"\n✅ Passes ({len(report.passes)}):")
        for pass_item in report.passes[:3]:  # Show first 3
            click.echo(f"  • {pass_item.get('description', 'Unknown pass')}")

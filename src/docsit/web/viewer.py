"""
Documentation viewer component for the web interface.

This module provides functionality for viewing and rendering documentation
content in the web interface.
"""

import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional
import markdown
from markdown.extensions import codehilite, toc, tables

logger = logging.getLogger(__name__)


class DocumentationViewer:
    """Documentation viewer for the web interface."""
    
    def __init__(self, docs_dir: Path):
        """Initialize the documentation viewer."""
        self.docs_dir = Path(docs_dir)
        self.markdown_processor = self._setup_markdown_processor()
        self._cache = {}
    
    def _setup_markdown_processor(self) -> markdown.Markdown:
        """Setup markdown processor with extensions."""
        extensions = [
            'codehilite',
            'toc',
            'tables',
            'fenced_code',
            'attr_list',
            'def_list',
            'footnotes',
            'md_in_html',
            'nl2br',
            'sane_lists'
        ]
        
        extension_configs = {
            'codehilite': {
                'css_class': 'highlight',
                'use_pygments': False,
                'guess_lang': True
            },
            'toc': {
                'permalink': True,
                'permalink_title': 'Link to this section'
            }
        }
        
        return markdown.Markdown(
            extensions=extensions,
            extension_configs=extension_configs
        )
    
    def get_overview(self) -> Dict[str, Any]:
        """Get documentation overview."""
        try:
            overview = {
                'title': 'Documentation Overview',
                'description': 'Welcome to the docsIT documentation',
                'modules': [],
                'total_modules': 0,
                'total_functions': 0,
                'total_classes': 0
            }
            
            # Scan documentation directory
            if self.docs_dir.exists():
                for item in self.docs_dir.rglob('*.md'):
                    if item.is_file():
                        module_info = self._analyze_documentation_file(item)
                        if module_info:
                            overview['modules'].append(module_info)
                            overview['total_modules'] += 1
                            overview['total_functions'] += module_info.get('functions', 0)
                            overview['total_classes'] += module_info.get('classes', 0)
            
            return overview
        except Exception as e:
            logger.error(f"Error getting documentation overview: {e}")
            return {
                'title': 'Documentation Overview',
                'description': 'Error loading documentation',
                'modules': [],
                'total_modules': 0,
                'total_functions': 0,
                'total_classes': 0
            }
    
    def get_documentation(self, path: str) -> Optional[Dict[str, Any]]:
        """Get documentation content for a specific path."""
        try:
            # Check cache first
            if path in self._cache:
                return self._cache[path]
            
            # Resolve file path
            file_path = self._resolve_documentation_path(path)
            if not file_path or not file_path.exists():
                return None
            
            # Read and process content
            content = file_path.read_text(encoding='utf-8')
            processed_content = self._process_documentation_content(content, file_path)
            
            # Cache the result
            self._cache[path] = processed_content
            
            return processed_content
        except Exception as e:
            logger.error(f"Error getting documentation for path {path}: {e}")
            return None
    
    def get_table_of_contents(self, path: str) -> List[Dict[str, Any]]:
        """Get table of contents for a document."""
        try:
            content = self.get_documentation(path)
            if not content:
                return []
            
            # Extract headings from markdown content
            headings = self._extract_headings(content.get('raw_content', ''))
            
            return headings
        except Exception as e:
            logger.error(f"Error getting table of contents for {path}: {e}")
            return []
    
    def get_cross_references(self, path: str) -> Dict[str, List[str]]:
        """Get cross-references for a document."""
        try:
            content = self.get_documentation(path)
            if not content:
                return {}
            
            # Extract cross-references from content
            references = self._extract_cross_references(content.get('raw_content', ''))
            
            return references
        except Exception as e:
            logger.error(f"Error getting cross-references for {path}: {e}")
            return {}
    
    def _resolve_documentation_path(self, path: str) -> Optional[Path]:
        """Resolve documentation path to file path."""
        # Handle different path formats
        if path.startswith('/'):
            path = path[1:]
        
        # Try different file extensions
        extensions = ['.md', '.html', '.rst']
        
        for ext in extensions:
            file_path = self.docs_dir / f"{path}{ext}"
            if file_path.exists():
                return file_path
        
        # Try as directory with index file
        for ext in extensions:
            file_path = self.docs_dir / path / f"index{ext}"
            if file_path.exists():
                return file_path
        
        return None
    
    def _process_documentation_content(self, content: str, file_path: Path) -> Dict[str, Any]:
        """Process documentation content."""
        try:
            # Reset markdown processor
            self.markdown_processor.reset()
            
            # Process markdown
            html_content = self.markdown_processor.convert(content)
            
            # Extract metadata
            metadata = self._extract_metadata(content)
            
            # Extract title
            title = metadata.get('title', self._extract_title_from_content(content))
            
            # Extract description
            description = metadata.get('description', self._extract_description_from_content(content))
            
            # Extract headings
            headings = self._extract_headings(content)
            
            # Extract code blocks
            code_blocks = self._extract_code_blocks(content)
            
            # Extract links
            links = self._extract_links(content)
            
            return {
                'title': title,
                'description': description,
                'content': html_content,
                'raw_content': content,
                'metadata': metadata,
                'headings': headings,
                'code_blocks': code_blocks,
                'links': links,
                'file_path': str(file_path),
                'last_modified': file_path.stat().st_mtime
            }
        except Exception as e:
            logger.error(f"Error processing documentation content: {e}")
            return {
                'title': 'Error',
                'description': 'Error processing content',
                'content': '<p>Error processing documentation content.</p>',
                'raw_content': content,
                'metadata': {},
                'headings': [],
                'code_blocks': [],
                'links': [],
                'file_path': str(file_path),
                'last_modified': 0
            }
    
    def _extract_metadata(self, content: str) -> Dict[str, Any]:
        """Extract metadata from content."""
        metadata = {}
        
        # Look for YAML front matter
        if content.startswith('---'):
            try:
                import yaml
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    yaml_content = parts[1].strip()
                    metadata = yaml.safe_load(yaml_content) or {}
            except Exception:
                pass
        
        return metadata
    
    def _extract_title_from_content(self, content: str) -> str:
        """Extract title from content."""
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('# '):
                return line[2:].strip()
            elif line.startswith('title:'):
                return line[6:].strip()
        return 'Untitled'
    
    def _extract_description_from_content(self, content: str) -> str:
        """Extract description from content."""
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('description:'):
                return line[12:].strip()
            elif line and not line.startswith('#') and not line.startswith('---'):
                # First non-heading, non-metadata line
                return line[:200] + '...' if len(line) > 200 else line
        return ''
    
    def _extract_headings(self, content: str) -> List[Dict[str, Any]]:
        """Extract headings from content."""
        headings = []
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            if line.startswith('#'):
                level = len(line) - len(line.lstrip('#'))
                title = line.lstrip('#').strip()
                
                # Generate anchor ID
                anchor_id = self._generate_anchor_id(title)
                
                headings.append({
                    'level': level,
                    'title': title,
                    'anchor_id': anchor_id,
                    'line_number': i + 1
                })
        
        return headings
    
    def _extract_code_blocks(self, content: str) -> List[Dict[str, Any]]:
        """Extract code blocks from content."""
        code_blocks = []
        lines = content.split('\n')
        in_code_block = False
        current_block = []
        current_language = None
        
        for i, line in enumerate(lines):
            if line.startswith('```'):
                if in_code_block:
                    # End of code block
                    code_blocks.append({
                        'language': current_language,
                        'code': '\n'.join(current_block),
                        'line_start': i - len(current_block),
                        'line_end': i
                    })
                    in_code_block = False
                    current_block = []
                    current_language = None
                else:
                    # Start of code block
                    in_code_block = True
                    current_language = line[3:].strip() or 'text'
            elif in_code_block:
                current_block.append(line)
        
        return code_blocks
    
    def _extract_links(self, content: str) -> List[Dict[str, str]]:
        """Extract links from content."""
        import re
        
        links = []
        
        # Markdown links [text](url)
        markdown_links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
        for text, url in markdown_links:
            links.append({
                'text': text,
                'url': url,
                'type': 'markdown'
            })
        
        # Direct URLs
        url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
        urls = re.findall(url_pattern, content)
        for url in urls:
            links.append({
                'text': url,
                'url': url,
                'type': 'direct'
            })
        
        return links
    
    def _extract_cross_references(self, content: str) -> Dict[str, List[str]]:
        """Extract cross-references from content."""
        references = {
            'internal': [],
            'external': [],
            'functions': [],
            'classes': [],
            'modules': []
        }
        
        # Extract internal references (links to other docs)
        internal_pattern = r'\[([^\]]+)\]\(([^)]+\.md)\)'
        internal_matches = re.findall(internal_pattern, content)
        for text, url in internal_matches:
            references['internal'].append({
                'text': text,
                'url': url
            })
        
        # Extract function references
        function_pattern = r'`([a-zA-Z_][a-zA-Z0-9_]*\([^)]*\))`'
        function_matches = re.findall(function_pattern, content)
        references['functions'] = function_matches
        
        # Extract class references
        class_pattern = r'`([A-Z][a-zA-Z0-9_]*)`'
        class_matches = re.findall(class_pattern, content)
        references['classes'] = class_matches
        
        return references
    
    def _generate_anchor_id(self, title: str) -> str:
        """Generate anchor ID from title."""
        import re
        
        # Convert to lowercase and replace spaces with hyphens
        anchor = title.lower()
        anchor = re.sub(r'[^\w\s-]', '', anchor)
        anchor = re.sub(r'[-\s]+', '-', anchor)
        return anchor.strip('-')
    
    def _analyze_documentation_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Analyze a documentation file for overview."""
        try:
            content = file_path.read_text(encoding='utf-8')
            
            # Extract basic info
            title = self._extract_title_from_content(content)
            description = self._extract_description_from_content(content)
            
            # Count functions and classes
            functions = len(re.findall(r'def\s+[a-zA-Z_][a-zA-Z0-9_]*\s*\(', content))
            classes = len(re.findall(r'class\s+[A-Z][a-zA-Z0-9_]*', content))
            
            return {
                'title': title,
                'description': description,
                'path': str(file_path.relative_to(self.docs_dir)),
                'functions': functions,
                'classes': classes,
                'size': file_path.stat().st_size
            }
        except Exception as e:
            logger.error(f"Error analyzing documentation file {file_path}: {e}")
            return None
    
    def clear_cache(self):
        """Clear the documentation cache."""
        self._cache.clear()
        logger.info("Documentation cache cleared")
    
    def refresh_documentation(self, path: str = None):
        """Refresh documentation content."""
        if path:
            if path in self._cache:
                del self._cache[path]
        else:
            self.clear_cache()
        
        logger.info(f"Documentation refreshed for path: {path or 'all'}")

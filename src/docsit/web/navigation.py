"""
Navigation manager for the web interface.

This module provides navigation functionality for the documentation system.
"""

import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)


class NavigationManager:
    """Navigation manager for the web interface."""
    
    def __init__(self, docs_dir: Path):
        """Initialize the navigation manager."""
        self.docs_dir = Path(docs_dir)
        self.navigation_tree = {}
        self._build_navigation_tree()
    
    def _build_navigation_tree(self):
        """Build navigation tree from documentation structure."""
        try:
            self.navigation_tree = {
                'root': {
                    'title': 'Documentation',
                    'path': '/',
                    'children': [],
                    'expanded': True
                }
            }
            
            if not self.docs_dir.exists():
                logger.warning(f"Documentation directory {self.docs_dir} does not exist")
                return
            
            # Build tree from directory structure
            self._build_tree_from_directory(self.docs_dir, self.navigation_tree['root'])
            
            logger.info("Navigation tree built successfully")
        except Exception as e:
            logger.error(f"Error building navigation tree: {e}")
            self.navigation_tree = {'root': {'title': 'Documentation', 'path': '/', 'children': []}}
    
    def _build_tree_from_directory(self, directory: Path, parent_node: Dict[str, Any]):
        """Build navigation tree from directory structure."""
        try:
            # Get all markdown files and directories
            items = []
            
            # Add directories first
            for item in sorted(directory.iterdir()):
                if item.is_dir() and not item.name.startswith('.'):
                    items.append((item, 'directory'))
            
            # Add markdown files
            for item in sorted(directory.iterdir()):
                if item.is_file() and item.suffix == '.md':
                    items.append((item, 'file'))
            
            # Process items
            for item, item_type in items:
                if item_type == 'directory':
                    # Create directory node
                    dir_node = {
                        'title': self._format_title(item.name),
                        'path': f"/{item.relative_to(self.docs_dir)}",
                        'type': 'directory',
                        'children': [],
                        'expanded': False
                    }
                    
                    # Recursively build children
                    self._build_tree_from_directory(item, dir_node)
                    
                    # Only add if it has children or markdown files
                    if dir_node['children'] or self._has_markdown_files(item):
                        parent_node['children'].append(dir_node)
                
                elif item_type == 'file':
                    # Create file node
                    title = self._extract_title_from_file(item)
                    file_node = {
                        'title': title,
                        'path': f"/{item.relative_to(self.docs_dir)}",
                        'type': 'file',
                        'children': [],
                        'expanded': False
                    }
                    
                    parent_node['children'].append(file_node)
        except Exception as e:
            logger.error(f"Error building tree from directory {directory}: {e}")
    
    def _has_markdown_files(self, directory: Path) -> bool:
        """Check if directory has markdown files."""
        try:
            return any(item.suffix == '.md' for item in directory.iterdir() if item.is_file())
        except Exception:
            return False
    
    def _format_title(self, name: str) -> str:
        """Format directory/file name as title."""
        # Remove file extension
        if name.endswith('.md'):
            name = name[:-3]
        
        # Replace underscores and hyphens with spaces
        name = name.replace('_', ' ').replace('-', ' ')
        
        # Capitalize words
        return ' '.join(word.capitalize() for word in name.split())
    
    def _extract_title_from_file(self, file_path: Path) -> str:
        """Extract title from markdown file."""
        try:
            content = file_path.read_text(encoding='utf-8')
            
            # Look for title in front matter
            if content.startswith('---'):
                try:
                    import yaml
                    parts = content.split('---', 2)
                    if len(parts) >= 3:
                        yaml_content = parts[1].strip()
                        metadata = yaml.safe_load(yaml_content) or {}
                        if 'title' in metadata:
                            return metadata['title']
                except Exception:
                    pass
            
            # Look for first heading
            lines = content.split('\n')
            for line in lines:
                line = line.strip()
                if line.startswith('# '):
                    return line[2:].strip()
            
            # Fall back to formatted filename
            return self._format_title(file_path.name)
        except Exception as e:
            logger.error(f"Error extracting title from {file_path}: {e}")
            return self._format_title(file_path.name)
    
    def get_navigation_tree(self) -> Dict[str, Any]:
        """Get the navigation tree."""
        return self.navigation_tree
    
    def get_navigation_context(self, current_path: str) -> Dict[str, Any]:
        """Get navigation context for current path."""
        try:
            # Find current node in tree
            current_node = self._find_node_by_path(current_path)
            
            if not current_node:
                return self.navigation_tree
            
            # Get parent path
            parent_path = self._get_parent_path(current_path)
            
            # Get siblings
            siblings = self._get_siblings(current_path)
            
            # Get children
            children = current_node.get('children', [])
            
            return {
                'current': current_node,
                'parent': parent_path,
                'siblings': siblings,
                'children': children,
                'breadcrumbs': self.get_breadcrumbs(current_path)
            }
        except Exception as e:
            logger.error(f"Error getting navigation context for {current_path}: {e}")
            return self.navigation_tree
    
    def get_breadcrumbs(self, current_path: str) -> List[Dict[str, str]]:
        """Get breadcrumbs for current path."""
        try:
            breadcrumbs = []
            
            # Add root
            breadcrumbs.append({
                'title': 'Home',
                'path': '/'
            })
            
            # Build path segments
            path_segments = current_path.strip('/').split('/')
            current_segment_path = ''
            
            for segment in path_segments:
                if segment:
                    current_segment_path += f'/{segment}'
                    
                    # Find node for this path
                    node = self._find_node_by_path(current_segment_path)
                    if node:
                        breadcrumbs.append({
                            'title': node['title'],
                            'path': current_segment_path
                        })
            
            return breadcrumbs
        except Exception as e:
            logger.error(f"Error getting breadcrumbs for {current_path}: {e}")
            return [{'title': 'Home', 'path': '/'}]
    
    def _find_node_by_path(self, path: str) -> Optional[Dict[str, Any]]:
        """Find node in tree by path."""
        try:
            if path == '/' or path == '':
                return self.navigation_tree['root']
            
            # Search recursively
            return self._search_node_recursive(self.navigation_tree['root'], path)
        except Exception as e:
            logger.error(f"Error finding node by path {path}: {e}")
            return None
    
    def _search_node_recursive(self, node: Dict[str, Any], target_path: str) -> Optional[Dict[str, Any]]:
        """Search for node recursively."""
        try:
            if node.get('path') == target_path:
                return node
            
            for child in node.get('children', []):
                result = self._search_node_recursive(child, target_path)
                if result:
                    return result
            
            return None
        except Exception:
            return None
    
    def _get_parent_path(self, current_path: str) -> Optional[Dict[str, str]]:
        """Get parent path information."""
        try:
            if current_path == '/' or current_path == '':
                return None
            
            # Get parent path
            parent_path = '/'.join(current_path.split('/')[:-1])
            if not parent_path:
                parent_path = '/'
            
            # Find parent node
            parent_node = self._find_node_by_path(parent_path)
            if parent_node:
                return {
                    'title': parent_node['title'],
                    'path': parent_path
                }
            
            return None
        except Exception as e:
            logger.error(f"Error getting parent path for {current_path}: {e}")
            return None
    
    def _get_siblings(self, current_path: str) -> List[Dict[str, Any]]:
        """Get sibling nodes."""
        try:
            if current_path == '/' or current_path == '':
                return []
            
            # Get parent path
            parent_path = '/'.join(current_path.split('/')[:-1])
            if not parent_path:
                parent_path = '/'
            
            # Find parent node
            parent_node = self._find_node_by_path(parent_path)
            if parent_node:
                return parent_node.get('children', [])
            
            return []
        except Exception as e:
            logger.error(f"Error getting siblings for {current_path}: {e}")
            return []
    
    def handle_navigation_request(self, path: str, action: str) -> Dict[str, Any]:
        """Handle navigation request (expand/collapse)."""
        try:
            node = self._find_node_by_path(path)
            if not node:
                return {'success': False, 'error': 'Node not found'}
            
            if action == 'expand':
                node['expanded'] = True
            elif action == 'collapse':
                node['expanded'] = False
            elif action == 'toggle':
                node['expanded'] = not node.get('expanded', False)
            else:
                return {'success': False, 'error': 'Invalid action'}
            
            return {
                'success': True,
                'expanded': node['expanded'],
                'path': path
            }
        except Exception as e:
            logger.error(f"Error handling navigation request: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_related_pages(self, current_path: str, limit: int = 5) -> List[Dict[str, str]]:
        """Get related pages for current path."""
        try:
            related_pages = []
            
            # Get siblings
            siblings = self._get_siblings(current_path)
            for sibling in siblings[:limit]:
                if sibling['path'] != current_path:
                    related_pages.append({
                        'title': sibling['title'],
                        'path': sibling['path']
                    })
            
            # If not enough siblings, get from parent's siblings
            if len(related_pages) < limit:
                parent_path = '/'.join(current_path.split('/')[:-1])
                if parent_path:
                    parent_siblings = self._get_siblings(parent_path)
                    for sibling in parent_siblings:
                        if len(related_pages) >= limit:
                            break
                        if sibling['path'] != current_path:
                            related_pages.append({
                                'title': sibling['title'],
                                'path': sibling['path']
                            })
            
            return related_pages[:limit]
        except Exception as e:
            logger.error(f"Error getting related pages for {current_path}: {e}")
            return []
    
    def get_navigation_stats(self) -> Dict[str, Any]:
        """Get navigation statistics."""
        try:
            def count_nodes(node):
                count = 1
                for child in node.get('children', []):
                    count += count_nodes(child)
                return count
            
            total_nodes = count_nodes(self.navigation_tree['root'])
            
            def count_by_type(node, node_type):
                count = 1 if node.get('type') == node_type else 0
                for child in node.get('children', []):
                    count += count_by_type(child, node_type)
                return count
            
            directories = count_by_type(self.navigation_tree['root'], 'directory')
            files = count_by_type(self.navigation_tree['root'], 'file')
            
            return {
                'total_nodes': total_nodes,
                'directories': directories,
                'files': files,
                'depth': self._get_max_depth(self.navigation_tree['root'])
            }
        except Exception as e:
            logger.error(f"Error getting navigation stats: {e}")
            return {'total_nodes': 0, 'directories': 0, 'files': 0, 'depth': 0}
    
    def _get_max_depth(self, node: Dict[str, Any], current_depth: int = 0) -> int:
        """Get maximum depth of navigation tree."""
        max_depth = current_depth
        
        for child in node.get('children', []):
            child_depth = self._get_max_depth(child, current_depth + 1)
            max_depth = max(max_depth, child_depth)
        
        return max_depth
    
    def rebuild_navigation(self):
        """Rebuild the navigation tree."""
        logger.info("Rebuilding navigation tree...")
        self._build_navigation_tree()
        logger.info("Navigation tree rebuilt successfully")

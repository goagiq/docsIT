"""
Search engine for the web interface.

This module provides search functionality for the documentation system.
"""

import logging
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from collections import defaultdict

logger = logging.getLogger(__name__)


class SearchEngine:
    """Search engine for documentation."""
    
    def __init__(self, docs_dir: Path):
        """Initialize the search engine."""
        self.docs_dir = Path(docs_dir)
        self.index = {}
        self._build_index()
    
    def _build_index(self):
        """Build search index from documentation files."""
        try:
            self.index = {}
            
            if not self.docs_dir.exists():
                logger.warning(f"Documentation directory {self.docs_dir} does not exist")
                return
            
            # Index all markdown files
            for file_path in self.docs_dir.rglob('*.md'):
                if file_path.is_file():
                    self._index_file(file_path)
            
            logger.info(f"Search index built with {len(self.index)} documents")
        except Exception as e:
            logger.error(f"Error building search index: {e}")
            self.index = {}
    
    def _index_file(self, file_path: Path):
        """Index a single file."""
        try:
            content = file_path.read_text(encoding='utf-8')
            relative_path = file_path.relative_to(self.docs_dir)
            
            # Extract title and description
            title = self._extract_title(content)
            description = self._extract_description(content)
            
            # Clean content for indexing
            clean_content = self._clean_content_for_indexing(content)
            
            # Extract keywords
            keywords = self._extract_keywords(content)
            
            # Create document entry
            doc_id = str(relative_path)
            self.index[doc_id] = {
                'title': title,
                'description': description,
                'content': clean_content,
                'keywords': keywords,
                'path': str(relative_path),
                'file_path': str(file_path),
                'sections': self._extract_sections(content)
            }
        except Exception as e:
            logger.error(f"Error indexing file {file_path}: {e}")
    
    def _extract_title(self, content: str) -> str:
        """Extract title from content."""
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('# '):
                return line[2:].strip()
            elif line.startswith('title:'):
                return line[6:].strip()
        return 'Untitled'
    
    def _extract_description(self, content: str) -> str:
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
    
    def _clean_content_for_indexing(self, content: str) -> str:
        """Clean content for indexing."""
        # Remove markdown syntax
        content = re.sub(r'#{1,6}\s+', '', content)  # Headers
        content = re.sub(r'\*\*([^*]+)\*\*', r'\1', content)  # Bold
        content = re.sub(r'\*([^*]+)\*', r'\1', content)  # Italic
        content = re.sub(r'`([^`]+)`', r'\1', content)  # Code
        content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', content)  # Links
        content = re.sub(r'```[\s\S]*?```', '', content)  # Code blocks
        content = re.sub(r'`[\s\S]*?`', '', content)  # Inline code
        
        # Remove extra whitespace
        content = re.sub(r'\s+', ' ', content)
        
        return content.strip()
    
    def _extract_keywords(self, content: str) -> List[str]:
        """Extract keywords from content."""
        keywords = set()
        
        # Extract function names
        functions = re.findall(r'def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(', content)
        keywords.update(functions)
        
        # Extract class names
        classes = re.findall(r'class\s+([A-Z][a-zA-Z0-9_]*)', content)
        keywords.update(classes)
        
        # Extract variable names
        variables = re.findall(r'([a-zA-Z_][a-zA-Z0-9_]*)\s*=', content)
        keywords.update(variables)
        
        # Extract import names
        imports = re.findall(r'import\s+([a-zA-Z_][a-zA-Z0-9_]*)', content)
        keywords.update(imports)
        
        # Extract from statements
        from_imports = re.findall(r'from\s+([a-zA-Z_][a-zA-Z0-9_.]*)', content)
        keywords.update(from_imports)
        
        return list(keywords)
    
    def _extract_sections(self, content: str) -> List[Dict[str, Any]]:
        """Extract sections from content."""
        sections = []
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            line = line.strip()
            if line.startswith('#'):
                level = len(line) - len(line.lstrip('#'))
                title = line.lstrip('#').strip()
                
                # Get section content (next few lines)
                section_content = []
                for j in range(i + 1, min(i + 10, len(lines))):
                    if lines[j].strip() and not lines[j].strip().startswith('#'):
                        section_content.append(lines[j].strip())
                    else:
                        break
                
                sections.append({
                    'level': level,
                    'title': title,
                    'content': ' '.join(section_content),
                    'line_number': i + 1
                })
        
        return sections
    
    def search(self, query: str, filters: Optional[Dict[str, Any]] = None, limit: int = 50) -> List[Dict[str, Any]]:
        """Search documentation."""
        try:
            if not query.strip():
                return []
            
            # Clean and tokenize query
            query_tokens = self._tokenize_query(query)
            
            # Search through index
            results = []
            for doc_id, doc_data in self.index.items():
                score = self._calculate_relevance_score(query_tokens, doc_data)
                
                if score > 0:
                    # Generate snippet
                    snippet = self._generate_snippet(query_tokens, doc_data)
                    
                    result = {
                        'title': doc_data['title'],
                        'description': doc_data['description'],
                        'snippet': snippet,
                        'url': f'/docs/{doc_data["path"]}',
                        'score': score,
                        'path': doc_data['path'],
                        'sections': doc_data['sections']
                    }
                    
                    results.append(result)
            
            # Sort by relevance score
            results.sort(key=lambda x: x['score'], reverse=True)
            
            # Apply filters
            if filters:
                results = self._apply_filters(results, filters)
            
            # Limit results
            return results[:limit]
        except Exception as e:
            logger.error(f"Error searching documentation: {e}")
            return []
    
    def _tokenize_query(self, query: str) -> List[str]:
        """Tokenize search query."""
        # Convert to lowercase and split on whitespace
        tokens = query.lower().split()
        
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        tokens = [token for token in tokens if token not in stop_words]
        
        return tokens
    
    def _calculate_relevance_score(self, query_tokens: List[str], doc_data: Dict[str, Any]) -> float:
        """Calculate relevance score for a document."""
        score = 0.0
        
        # Title matches (highest weight)
        title_lower = doc_data['title'].lower()
        for token in query_tokens:
            if token in title_lower:
                score += 10.0
        
        # Description matches (medium weight)
        description_lower = doc_data['description'].lower()
        for token in query_tokens:
            if token in description_lower:
                score += 5.0
        
        # Content matches (lower weight)
        content_lower = doc_data['content'].lower()
        for token in query_tokens:
            if token in content_lower:
                score += 1.0
        
        # Keyword matches (medium weight)
        keywords_lower = [kw.lower() for kw in doc_data['keywords']]
        for token in query_tokens:
            if token in keywords_lower:
                score += 3.0
        
        # Section matches (medium weight)
        for section in doc_data['sections']:
            section_content_lower = section['content'].lower()
            section_title_lower = section['title'].lower()
            
            for token in query_tokens:
                if token in section_title_lower:
                    score += 4.0
                elif token in section_content_lower:
                    score += 2.0
        
        return score
    
    def _generate_snippet(self, query_tokens: List[str], doc_data: Dict[str, Any]) -> str:
        """Generate search result snippet."""
        content = doc_data['content']
        
        # Find the best match in content
        best_match = None
        best_score = 0
        
        # Split content into sentences
        sentences = re.split(r'[.!?]+', content)
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            score = 0
            
            for token in query_tokens:
                if token in sentence_lower:
                    score += 1
            
            if score > best_score:
                best_score = score
                best_match = sentence.strip()
        
        # If no good match found, use description
        if not best_match or best_score == 0:
            best_match = doc_data['description']
        
        # Truncate if too long
        if len(best_match) > 200:
            best_match = best_match[:200] + '...'
        
        return best_match
    
    def _apply_filters(self, results: List[Dict[str, Any]], filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Apply filters to search results."""
        filtered_results = results
        
        # Filter by path
        if 'path' in filters:
            path_filter = filters['path']
            filtered_results = [r for r in filtered_results if path_filter in r['path']]
        
        # Filter by minimum score
        if 'min_score' in filters:
            min_score = filters['min_score']
            filtered_results = [r for r in filtered_results if r['score'] >= min_score]
        
        # Filter by section
        if 'section' in filters:
            section_filter = filters['section']
            filtered_results = [r for r in filtered_results 
                              if any(section_filter.lower() in s['title'].lower() 
                                    for s in r['sections'])]
        
        return filtered_results
    
    def get_suggestions(self, query: str, limit: int = 10) -> List[str]:
        """Get search suggestions based on query."""
        try:
            suggestions = set()
            query_lower = query.lower()
            
            # Get suggestions from titles
            for doc_data in self.index.values():
                title = doc_data['title']
                if query_lower in title.lower():
                    suggestions.add(title)
            
            # Get suggestions from keywords
            for doc_data in self.index.values():
                for keyword in doc_data['keywords']:
                    if query_lower in keyword.lower():
                        suggestions.add(keyword)
            
            # Get suggestions from section titles
            for doc_data in self.index.values():
                for section in doc_data['sections']:
                    title = section['title']
                    if query_lower in title.lower():
                        suggestions.add(title)
            
            # Convert to list and sort
            suggestions_list = list(suggestions)
            suggestions_list.sort()
            
            return suggestions_list[:limit]
        except Exception as e:
            logger.error(f"Error getting search suggestions: {e}")
            return []
    
    def rebuild_index(self):
        """Rebuild the search index."""
        logger.info("Rebuilding search index...")
        self._build_index()
        logger.info("Search index rebuilt successfully")
    
    def get_index_stats(self) -> Dict[str, Any]:
        """Get search index statistics."""
        total_docs = len(self.index)
        total_keywords = sum(len(doc['keywords']) for doc in self.index.values())
        total_sections = sum(len(doc['sections']) for doc in self.index.values())
        
        return {
            'total_documents': total_docs,
            'total_keywords': total_keywords,
            'total_sections': total_sections,
            'index_size': len(str(self.index))
        }

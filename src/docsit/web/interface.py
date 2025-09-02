"""
Web interface for interactive documentation.

This module provides the main web interface for viewing and interacting
with generated documentation.
"""

import logging
import os
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime

from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

logger = logging.getLogger(__name__)


class SearchRequest(BaseModel):
    """Request model for search functionality."""
    
    query: str
    filters: Optional[Dict[str, Any]] = None
    limit: int = 50


class NavigationRequest(BaseModel):
    """Request model for navigation requests."""
    
    path: str
    action: str  # 'navigate', 'expand', 'collapse'


class WebInterface:
    """Main web interface for interactive documentation."""
    
    def __init__(self, app: FastAPI, docs_dir: str = "docs"):
        """Initialize the web interface."""
        self.app = app
        self.docs_dir = Path(docs_dir)
        self.templates_dir = Path("templates/web")
        
        # Ensure directories exist
        self.docs_dir.mkdir(exist_ok=True)
        self.templates_dir.mkdir(parents=True, exist_ok=True)
        
        # Setup templates
        self.templates = Jinja2Templates(directory=str(self.templates_dir))
        
        # Setup static files
        static_dir = self.templates_dir / "static"
        static_dir.mkdir(exist_ok=True)
        
        # Mount static files
        self.app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")
        
        # Register routes
        self._register_routes()
        
        # Initialize components
        self._initialize_components()
    
    def _initialize_components(self):
        """Initialize web interface components."""
        from .viewer import DocumentationViewer
        from .search import SearchEngine
        from .navigation import NavigationManager
        
        self.viewer = DocumentationViewer(self.docs_dir)
        self.search_engine = SearchEngine(self.docs_dir)
        self.navigation = NavigationManager(self.docs_dir)
    
    def _register_routes(self):
        """Register web interface routes."""
        
        @self.app.get("/", response_class=HTMLResponse)
        async def index(request: Request):
            """Main documentation index page."""
            try:
                # Get documentation overview
                overview = self.viewer.get_overview()
                
                return self.templates.TemplateResponse(
                    "index.html",
                    {
                        "request": request,
                        "title": "docsIT Documentation",
                        "overview": overview,
                        "navigation": self.navigation.get_navigation_tree()
                    }
                )
            except Exception as e:
                logger.error(f"Error rendering index page: {e}")
                raise HTTPException(status_code=500, detail=str(e))

        @self.app.get("/docs/{path:path}", response_class=HTMLResponse)
        async def view_documentation(request: Request, path: str):
            """View specific documentation."""
            try:
                # Get documentation content
                content = self.viewer.get_content(path)
                
                return self.templates.TemplateResponse(
                    "documentation.html",
                    {
                        "request": request,
                        "title": f"docsIT - {path}",
                        "content": content,
                        "navigation": self.navigation.get_navigation_tree()
                    }
                )
            except Exception as e:
                logger.error(f"Error rendering documentation: {e}")
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/api/search", response_class=JSONResponse)
        async def search_documentation(request: SearchRequest):
            """Search documentation."""
            try:
                results = self.search_engine.search(request.query, request.filters, request.limit)
                return {"results": results, "query": request.query}
            except Exception as e:
                logger.error(f"Error searching documentation: {e}")
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/api/navigation", response_class=JSONResponse)
        async def handle_navigation(request: NavigationRequest):
            """Handle navigation requests."""
            try:
                if request.action == "navigate":
                    result = self.navigation.navigate_to(request.path)
                elif request.action == "expand":
                    result = self.navigation.expand_node(request.path)
                elif request.action == "collapse":
                    result = self.navigation.collapse_node(request.path)
                else:
                    raise HTTPException(status_code=400, detail="Invalid action")
                
                return result
            except Exception as e:
                logger.error(f"Error handling navigation: {e}")
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.get("/dashboard", response_class=HTMLResponse)
        async def unified_dashboard(request: Request):
            """Serve the unified dashboard."""
            try:
                # Import analytics manager to get RMF metrics
                from ..analytics.manager import AnalyticsManager
                from ..intelligence.manager import IntelligenceManager
                
                # Initialize managers
                analytics_manager = AnalyticsManager()
                intelligence_manager = IntelligenceManager()
                
                # Get current project path
                project_path = str(Path.cwd())
                
                # Collect RMF metrics
                rmf_metrics = analytics_manager.collect_rmf_metrics(project_path)
                
                # Get intelligence insights
                intelligence_insights = intelligence_manager.get_project_insights(project_path)
                
                # Prepare dashboard data
                dashboard_data = {
                    "request": request,
                    "title": "docsIT Unified Dashboard",
                    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "version": "1.0.0",
                    "rmf": rmf_metrics,
                    "intelligence": intelligence_insights or {},
                    "analytics": {
                        "status": "active",
                        "last_update": datetime.now().isoformat()
                    },
                    "documentation": {
                        "overall_coverage": 85,
                        "status": "healthy",
                        "recommendations": [
                            "Update API documentation",
                            "Add code examples",
                            "Include troubleshooting guide"
                        ]
                    },
                    "git": {
                        "total_commits": 150,
                        "current_branch": "main",
                        "ahead_count": 0,
                        "behind_count": 0,
                        "status": "healthy"
                    },
                    "mcp": {
                        "total_tools": 25,
                        "active_connections": 3,
                        "uptime": "2d 5h 30m",
                        "response_time": 45,
                        "status": "healthy"
                    }
                }
                
                return self.templates.TemplateResponse(
                    "unified_dashboard.html",
                    dashboard_data
                )
            except Exception as e:
                logger.error(f"Error rendering unified dashboard: {e}")
                raise HTTPException(status_code=500, detail=str(e))
    
    def generate_static_assets(self):
        """Generate static assets for the web interface."""
        # Generate JavaScript
        js_code = self.get_javascript_code()
        js_path = self.templates_dir / "static" / "interface.js"
        js_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(js_path, 'w', encoding='utf-8') as f:
            f.write(js_code)
        
        logger.info(f"Generated JavaScript: {js_path}")
        
        # Generate CSS
        css_code = self._generate_css()
        css_path = self.templates_dir / "static" / "interface.css"
        
        with open(css_path, 'w', encoding='utf-8') as f:
            f.write(css_code)
        
        logger.info(f"Generated CSS: {css_path}")

    def _generate_css(self) -> str:
        """Generate CSS for the web interface."""
        return """
    /* Basic styling for the web interface */
    .web-interface {
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        line-height: 1.6;
        color: #333;
    }
    
    .sidebar {
        width: 250px;
        background: #f8f9fa;
        border-right: 1px solid #dee2e6;
        padding: 1rem;
    }
    
    .content {
        flex: 1;
        padding: 2rem;
    }
    
    .search-input {
        width: 100%;
        padding: 0.5rem;
        border: 1px solid #ced4da;
        border-radius: 0.25rem;
        margin-bottom: 1rem;
    }
    
    .code-block {
        background: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 0.25rem;
        padding: 1rem;
        overflow-x: auto;
    }
    """

    def get_javascript_code(self) -> str:
        """Return the JavaScript code for the web interface."""
        return """
    // Syntax highlighting
    function setupSyntaxHighlighting() {
        // Simple syntax highlighting for code blocks
        const codeBlocks = document.querySelectorAll('pre code');
        codeBlocks.forEach(block => {
            highlightCode(block);
        });
    }
    
    function highlightCode(block) {
        const code = block.textContent;
        const language = detectLanguage(code);
        
        if (language === 'python') {
            block.innerHTML = highlightPython(code);
        } else if (language === 'javascript') {
            block.innerHTML = highlightJavaScript(code);
        } else if (language === 'json') {
            block.innerHTML = highlightJSON(code);
        }
    }
    
    function detectLanguage(code) {
        // Simple language detection based on code patterns
        if (code.includes('def ') || code.includes('import ') || code.includes('class ')) {
            return 'python';
        } else if (code.includes('function ') || code.includes('const ') || code.includes('let ')) {
            return 'javascript';
        } else if (code.startsWith('{') || code.startsWith('[')) {
            return 'json';
        }
        return 'text';
    }
    
    function highlightPython(code) {
        return code
            .replace(/\\b(def|class|import|from|if|else|elif|for|while|try|except|finally|with|as|return|yield|lambda)\\b/g, '<span class="keyword">$1</span>')
            .replace(/\\b(True|False|None)\\b/g, '<span class="constant">$1</span>')
            .replace(/\\b\\d+\\.?\\d*\\b/g, '<span class="number">$&</span>')
            .replace(/"[^"]*"/g, '<span class="string">$&</span>')
            .replace(/'[^']*'/g, '<span class="string">$&</span>')
            .replace(/#.*$/gm, '<span class="comment">$&</span>');
    }
    
    function highlightJavaScript(code) {
        return code
            .replace(/\\b(function|const|let|var|if|else|for|while|try|catch|finally|return|class|extends|import|export)\\b/g, '<span class="keyword">$1</span>')
            .replace(/\\b(true|false|null|undefined)\\b/g, '<span class="constant">$1</span>')
            .replace(/\\b\\d+\\.?\\d*\\b/g, '<span class="number">$&</span>')
            .replace(/"[^"]*"/g, '<span class="string">$&</span>')
            .replace(/'[^']*'/g, '<span class="string">$&</span>')
            .replace(/\\/\\/.*$/gm, '<span class="comment">$&</span>')
            .replace(/\\/\\*[\\s\\S]*?\\*\\//g, '<span class="comment">$&</span>');
    }
    
    function highlightJSON(code) {
        return code
            .replace(/"[^"]*":/g, '<span class="key">$&</span>')
            .replace(/"[^"]*"/g, '<span class="string">$&</span>')
            .replace(/\\b\\d+\\.?\\d*\\b/g, '<span class="number">$&</span>')
            .replace(/\\b(true|false|null)\\b/g, '<span class="constant">$1</span>');
    }
    
    // Responsive design
    function setupResponsiveDesign() {
        const sidebar = document.querySelector('.sidebar');
        const content = document.querySelector('.content');
        
        if (!sidebar || !content) return;
        
        // Toggle sidebar on mobile
        const toggleButton = document.createElement('button');
        toggleButton.className = 'sidebar-toggle';
        toggleButton.innerHTML = '☰';
        toggleButton.style.display = 'none';
        
        document.querySelector('.header-content').appendChild(toggleButton);
        
        toggleButton.addEventListener('click', () => {
            sidebar.classList.toggle('mobile-open');
        });
        
        // Handle window resize
        window.addEventListener('resize', () => {
            if (window.innerWidth <= 768) {
                toggleButton.style.display = 'block';
                sidebar.classList.remove('mobile-open');
            } else {
                toggleButton.style.display = 'none';
                sidebar.classList.remove('mobile-open');
            }
        });
    }
    
    // Keyboard shortcuts
    function setupKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            // Ctrl/Cmd + K for search
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                const searchInput = document.querySelector('.search-input');
                if (searchInput) {
                    searchInput.focus();
                }
            }
            
            // Escape to clear search
            if (e.key === 'Escape') {
                const searchInput = document.querySelector('.search-input');
                if (searchInput && document.activeElement === searchInput) {
                    searchInput.value = '';
                    clearSearchResults();
                }
            }
        });
    }
    
    // Initialize when DOM is loaded
    document.addEventListener('DOMContentLoaded', () => {
        setupSyntaxHighlighting();
        setupResponsiveDesign();
        setupKeyboardShortcuts();
    });
    """

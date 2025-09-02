#!/usr/bin/env python3
"""
MCP Server Setup Script
Automatically creates a new MCP server project from templates

Usage:
    python setup.py --project-name "My Project" --port 8400
    python setup.py --help
"""

import os
import sys
import shutil
import argparse
import subprocess
from pathlib import Path

def print_banner():
    """Print setup banner."""
    print("=" * 70)
    print("🚀 MCP Server Template Setup")
    print("=" * 70)
    print("This script will create a new MCP server project with:")
    print("✅ FastAPI application")
    print("✅ MCP protocol integration")
    print("✅ HTTP tool endpoints")
    print("✅ REST API endpoints")
    print("✅ Comprehensive error handling")
    print("✅ Logging and monitoring")
    print("=" * 70)

def check_prerequisites():
    """Check if prerequisites are met."""
    print("🔍 Checking prerequisites...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Check if pip is available
    try:
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      capture_output=True, check=True)
        print("✅ pip is available")
    except subprocess.CalledProcessError:
        print("❌ pip is not available")
        return False
    
    return True

def create_project_structure(project_name, port, host):
    """Create the project directory structure."""
    print(f"📁 Creating project structure for '{project_name}'...")
    
    # Create project directory
    project_dir = Path(project_name)
    if project_dir.exists():
        print(f"❌ Project directory '{project_name}' already exists")
        return None
    
    project_dir.mkdir()
    
    # Create subdirectories
    (project_dir / "src").mkdir()
    (project_dir / "docs").mkdir()
    (project_dir / "tests").mkdir()
    (project_dir / "logs").mkdir()
    
    print(f"✅ Project directory structure created")
    return project_dir

def copy_template_files(project_dir, port, host):
    """Copy template files to the project directory."""
    print("📋 Copying template files...")
    
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    
    # Copy main files
    files_to_copy = [
        ("deployment.py", "deployment.py"),
        ("main.py", "main.py"),
        ("requirements.txt", "requirements.txt")
    ]
    
    for template_file, target_file in files_to_copy:
        template_path = script_dir / template_file
        target_path = project_dir / target_file
        
        if template_path.exists():
            shutil.copy2(template_path, target_path)
            print(f"✅ Copied {template_file}")
        else:
            print(f"❌ Template file {template_file} not found")
            return False
    
    # Create .env file
    env_content = f"""# MCP Server Configuration
PORT={port}
HOST={host}
DEBUG=true
LOG_LEVEL=info

# Optional: Add your custom environment variables here
# API_KEY=your_api_key_here
# DATABASE_URL=your_database_url_here
"""
    
    with open(project_dir / ".env", "w") as f:
        f.write(env_content)
    print("✅ Created .env file")
    
    # Create README.md
    readme_content = f"""# {project_dir.name}

MCP Server built with FastAPI and FastApiMCP.

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the server:**
   ```bash
   python main.py
   ```

3. **Test HTTP tools:**
   ```bash
   curl -X POST "http://{host}:{port}/tool/analyze_codebase?path=."
   ```

## Available Endpoints

- **REST API**: http://{host}:{port}/api
- **MCP Endpoint**: http://{host}:{port}/mcp
- **HTTP Tools**: http://{host}:{port}/tool
- **API Docs**: http://{host}:{port}/api/docs
- **Health Check**: http://{host}:{port}/api/health

## Project Structure

```
{project_dir.name}/
├── main.py              # Server entry point
├── deployment.py        # Core FastAPI app
├── requirements.txt     # Dependencies
├── .env                # Environment variables
├── src/                # Source code
├── docs/               # Documentation
├── tests/              # Tests
└── logs/               # Log files
```

## Customization

1. **Update deployment.py**: Modify models, functions, and endpoints
2. **Update main.py**: Change server configuration and messages
3. **Add your tools**: Implement your specific business logic
4. **Configure authentication**: Set up your security requirements

## Troubleshooting

- **Port in use**: Change PORT in .env or kill conflicting processes
- **Import errors**: Check Python path and virtual environment
- **MCP issues**: Use HTTP tools as fallback (they're 100% reliable)

## Support

For issues and questions, refer to the MCP Server Implementation Guide.
"""
    
    with open(project_dir / "README.md", "w") as f:
        f.write(readme_content)
    print("✅ Created README.md")
    
    return True

def customize_files(project_dir, project_name, port, host):
    """Customize the copied files for the specific project."""
    print("🔧 Customizing files for your project...")
    
    # Customize deployment.py
    deployment_file = project_dir / "deployment.py"
    if deployment_file.exists():
        content = deployment_file.read_text()
        content = content.replace("Your MCP Server", project_name)
        content = content.replace("MCP Server with FastAPI integration", f"{project_name} - MCP Server with FastAPI integration")
        deployment_file.write_text(content)
        print("✅ Customized deployment.py")
    
    # Customize main.py
    main_file = project_dir / "main.py"
    if main_file.exists():
        content = main_file.read_text()
        content = content.replace("Your MCP Server", project_name)
        content = content.replace("FastAPI + MCP Server for tool integration", f"{project_name} - FastAPI + MCP Server for tool integration")
        main_file.write_text(content)
        print("✅ Customized main.py")
    
    # Customize requirements.txt (update port if different from default)
    if port != 8400:
        requirements_file = project_dir / "requirements.txt"
        if requirements_file.exists():
            content = requirements_file.read_text()
            # Add a comment about the custom port
            content += f"\n# Custom port: {port}\n"
            requirements_file.write_text(content)
            print("✅ Updated requirements.txt with custom port")
    
    return True

def create_virtual_environment(project_dir):
    """Create a virtual environment for the project."""
    print("🐍 Creating virtual environment...")
    
    try:
        # Create virtual environment
        subprocess.run([sys.executable, "-m", "venv", "venv"], 
                      cwd=project_dir, check=True, capture_output=True)
        print("✅ Virtual environment created")
        
        # Determine activation script path
        if os.name == "nt":  # Windows
            activate_script = project_dir / "venv" / "Scripts" / "activate.bat"
            pip_path = project_dir / "venv" / "Scripts" / "pip.exe"
        else:  # Unix/Linux/macOS
            activate_script = project_dir / "venv" / "bin" / "activate"
            pip_path = project_dir / "venv" / "bin" / "pip"
        
        print(f"✅ Virtual environment ready")
        print(f"   Activate: {activate_script}")
        print(f"   Pip: {pip_path}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def install_dependencies(project_dir):
    """Install project dependencies."""
    print("📦 Installing dependencies...")
    
    try:
        # Determine pip path
        if os.name == "nt":  # Windows
            pip_path = project_dir / "venv" / "Scripts" / "pip.exe"
        else:  # Unix/Linux/macOS
            pip_path = project_dir / "venv" / "bin" / "pip"
        
        # Install dependencies
        subprocess.run([str(pip_path), "install", "-r", "requirements.txt"], 
                      cwd=project_dir, check=True, capture_output=True)
        print("✅ Dependencies installed successfully")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        print("💡 You can install them manually:")
        print(f"   {pip_path} install -r requirements.txt")
        return False

def create_startup_script(project_dir, project_name):
    """Create startup scripts for easy server management."""
    print("🚀 Creating startup scripts...")
    
    # Windows batch file
    if os.name == "nt":
        startup_bat = f"""@echo off
echo Starting {project_name} MCP Server...
echo.
echo Activating virtual environment...
call venv\\Scripts\\activate.bat
echo.
echo Starting server...
python main.py
pause
"""
        with open(project_dir / "start_server.bat", "w") as f:
            f.write(startup_bat)
        print("✅ Created start_server.bat")
    
    # Unix/Linux/macOS shell script
    startup_sh = f"""#!/bin/bash
echo "Starting {project_name} MCP Server..."
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo ""
echo "Starting server..."
python main.py
"""
    
    startup_sh_path = project_dir / "start_server.sh"
    with open(startup_sh_path, "w") as f:
        f.write(startup_sh)
    
    # Make shell script executable
    if os.name != "nt":
        os.chmod(startup_sh_path, 0o755)
    
    print("✅ Created start_server.sh")
    
    return True

def print_success_message(project_dir, project_name, port, host):
    """Print success message with next steps."""
    print("\n" + "=" * 70)
    print("🎉 MCP Server Project Created Successfully!")
    print("=" * 70)
    print(f"📁 Project: {project_dir.absolute()}")
    print(f"🌐 Server will run on: http://{host}:{port}")
    print("\n📋 Next Steps:")
    print("1. Navigate to your project:")
    print(f"   cd {project_dir}")
    print("\n2. Activate virtual environment:")
    if os.name == "nt":  # Windows
        print("   venv\\Scripts\\activate")
    else:  # Unix/Linux/macOS
        print("   source venv/bin/activate")
    print("\n3. Start the server:")
    print("   python main.py")
    print("\n4. Test your server:")
    print(f"   curl -X POST \"http://{host}:{port}/tool/analyze_codebase?path=.\"")
    print("\n5. View API documentation:")
    print(f"   http://{host}:{port}/api/docs")
    print("\n" + "=" * 70)
    print("🚀 Your MCP server is ready to use!")
    print("=" * 70)

def main():
    """Main setup function."""
    parser = argparse.ArgumentParser(description="Create a new MCP server project")
    parser.add_argument("--project-name", "-n", required=True, 
                       help="Name of the project")
    parser.add_argument("--port", "-p", type=int, default=8400,
                       help="Port for the server (default: 8400)")
    parser.add_argument("--host", default="127.0.0.1",
                       help="Host for the server (default: 127.0.0.1)")
    parser.add_argument("--skip-deps", action="store_true",
                       help="Skip dependency installation")
    parser.add_argument("--skip-venv", action="store_true",
                       help="Skip virtual environment creation")
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Check prerequisites
    if not check_prerequisites():
        print("❌ Prerequisites not met. Please fix the issues above.")
        sys.exit(1)
    
    # Create project structure
    project_dir = create_project_structure(args.project_name, args.port, args.host)
    if not project_dir:
        sys.exit(1)
    
    # Copy template files
    if not copy_template_files(project_dir, args.port, args.host):
        print("❌ Failed to copy template files.")
        sys.exit(1)
    
    # Customize files
    if not customize_files(project_dir, args.project_name, args.port, args.host):
        print("❌ Failed to customize files.")
        sys.exit(1)
    
    # Create virtual environment
    if not args.skip_venv:
        if not create_virtual_environment(project_dir):
            print("⚠️  Virtual environment creation failed, but continuing...")
    
    # Install dependencies
    if not args.skip_deps and not args.skip_venv:
        if not install_dependencies(project_dir):
            print("⚠️  Dependency installation failed, but continuing...")
    
    # Create startup scripts
    create_startup_script(project_dir, args.project_name)
    
    # Print success message
    print_success_message(project_dir, args.project_name, args.port, args.host)

if __name__ == "__main__":
    main()

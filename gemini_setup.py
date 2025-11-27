"""
Configuration and Setup Guide for Gemini AI Integration
"""

import os
import sys

def check_gemini_setup():
    """
    Check if Gemini API is properly configured
    
    Returns:
        dict: Configuration status and instructions
    """
    api_key = os.getenv('GEMINI_API_KEY')
    
    status = {
        "api_key_configured": bool(api_key),
        "api_key_length": len(api_key) if api_key else 0,
        "environment": "Development" if api_key else "Limited",
        "features_available": [],
        "setup_required": not bool(api_key)
    }
    
    if api_key:
        status["features_available"] = [
            "🔬 Advanced Disease Analysis",
            "🌱 AI-Powered Crop Identification", 
            "💊 Intelligent Fertilizer Recommendations",
            "🛡️ Comprehensive Prevention Strategies",
            "📊 Executive Summary Reports",
            "🎯 Integrated Management Plans"
        ]
    else:
        status["features_available"] = [
            "📋 Basic Disease Detection",
            "📖 Database-Driven Recommendations",
            "🔄 Standard Analysis Pipeline"
        ]
    
    return status

def get_setup_instructions():
    """
    Get step-by-step setup instructions for Gemini API
    
    Returns:
        dict: Detailed setup instructions
    """
    return {
        "step_1": {
            "title": "Get Gemini API Key",
            "description": "Visit Google AI Studio to get your free API key",
            "url": "https://aistudio.google.com/app/apikey",
            "instructions": [
                "1. Go to https://aistudio.google.com/app/apikey",
                "2. Sign in with your Google account",
                "3. Click 'Create API Key'",
                "4. Copy the generated API key"
            ]
        },
        "step_2": {
            "title": "Set Environment Variable",
            "description": "Configure the API key in your environment",
            "windows": [
                "Option 1 (Temporary - Current Session):",
                "set GEMINI_API_KEY=your_api_key_here",
                "",
                "Option 2 (Permanent - System Environment):",
                "1. Right-click 'This PC' → Properties",
                "2. Click 'Advanced system settings'",
                "3. Click 'Environment Variables'",
                "4. Click 'New' under System variables",
                "5. Variable name: GEMINI_API_KEY",
                "6. Variable value: your_api_key_here",
                "7. Click OK and restart command prompt"
            ],
            "linux_mac": [
                "Option 1 (Temporary - Current Session):",
                "export GEMINI_API_KEY=your_api_key_here",
                "",
                "Option 2 (Permanent - Add to ~/.bashrc or ~/.zshrc):",
                "echo 'export GEMINI_API_KEY=your_api_key_here' >> ~/.bashrc",
                "source ~/.bashrc"
            ]
        },
        "step_3": {
            "title": "Install Required Package",
            "description": "Ensure the Gemini package is installed",
            "command": "pip install google-generativeai>=0.3.0",
            "verification": "python -c \"import google.generativeai; print('✅ Gemini package installed')\""
        },
        "step_4": {
            "title": "Restart Application",
            "description": "Restart the Cotton Disease Webapp to enable Gemini features",
            "instructions": [
                "1. Stop the current Flask application (Ctrl+C)",
                "2. Run the webapp again: python app.py",
                "3. Look for '✅ Gemini AI Active' in the startup messages"
            ]
        }
    }

def verify_installation():
    """
    Verify that all components are properly installed and configured
    
    Returns:
        dict: Verification results
    """
    results = {
        "timestamp": str(os.popen('date').read().strip()),
        "checks": {}
    }
    
    # Check Python version
    python_version = sys.version_info
    results["checks"]["python_version"] = {
        "status": "✅" if python_version >= (3, 7) else "❌",
        "version": f"{python_version.major}.{python_version.minor}.{python_version.micro}",
        "requirement": "Python 3.7+",
        "passed": python_version >= (3, 7)
    }
    
    # Check required packages
    required_packages = {
        "flask": "Flask",
        "google.generativeai": "google-generativeai",
        "PIL": "Pillow",
        "torch": "torch",
        "cv2": "opencv-python"
    }
    
    for import_name, package_name in required_packages.items():
        try:
            __import__(import_name)
            results["checks"][package_name] = {
                "status": "✅",
                "installed": True,
                "error": None
            }
        except ImportError as e:
            results["checks"][package_name] = {
                "status": "❌",
                "installed": False,
                "error": str(e),
                "install_command": f"pip install {package_name}"
            }
    
    # Check API key
    api_key = os.getenv('GEMINI_API_KEY')
    results["checks"]["gemini_api_key"] = {
        "status": "✅" if api_key else "⚠️",
        "configured": bool(api_key),
        "length": len(api_key) if api_key else 0,
        "message": "API key configured" if api_key else "API key not set - limited functionality"
    }
    
    # Check file structure
    expected_files = [
        "app.py",
        "gemini_integration.py",
        "cotton_disease_analyzer.py",
        "crop_identifier.py",
        "fertilizer_recommender.py",
        "prevention_strategies.py"
    ]
    
    for filename in expected_files:
        if os.path.exists(filename):
            results["checks"][f"file_{filename}"] = {
                "status": "✅",
                "exists": True
            }
        else:
            results["checks"][f"file_{filename}"] = {
                "status": "❌",
                "exists": False,
                "message": f"Missing required file: {filename}"
            }
    
    # Overall status
    all_critical_passed = (
        results["checks"]["python_version"]["passed"] and
        results["checks"]["Flask"]["installed"] and
        results["checks"]["google-generativeai"]["installed"] and
        results["checks"]["file_app.py"]["exists"]
    )
    
    results["overall_status"] = {
        "ready": all_critical_passed,
        "gemini_enabled": bool(api_key),
        "message": "🎉 Ready for full AI-powered analysis!" if (all_critical_passed and api_key) 
                  else "⚠️ Basic functionality available" if all_critical_passed 
                  else "❌ Setup incomplete - check failed items"
    }
    
    return results

def print_status_report():
    """Print a comprehensive status report"""
    print("\n" + "="*80)
    print("🌿 COTTON DISEASE WEBAPP - GEMINI AI INTEGRATION STATUS")
    print("="*80)
    
    # Check setup
    setup_status = check_gemini_setup()
    print(f"\n📊 CURRENT STATUS:")
    print(f"   Environment: {setup_status['environment']}")
    print(f"   API Key: {'✅ Configured' if setup_status['api_key_configured'] else '❌ Not Set'}")
    print(f"   Setup Required: {'Yes' if setup_status['setup_required'] else 'No'}")
    
    print(f"\n🎯 AVAILABLE FEATURES:")
    for feature in setup_status['features_available']:
        print(f"   {feature}")
    
    # Run verification
    verification = verify_installation()
    print(f"\n🔍 SYSTEM VERIFICATION:")
    
    for check_name, check_result in verification["checks"].items():
        if "file_" not in check_name:  # Skip file checks in summary
            status_icon = check_result.get("status", "❓")
            print(f"   {status_icon} {check_name}")
            if not check_result.get("installed", True) and not check_result.get("configured", True):
                if "install_command" in check_result:
                    print(f"      → Fix: {check_result['install_command']}")
    
    print(f"\n🎯 OVERALL STATUS: {verification['overall_status']['message']}")
    
    # Show setup instructions if needed
    if setup_status['setup_required']:
        print(f"\n📋 QUICK SETUP:")
        instructions = get_setup_instructions()
        print(f"   1. Get API Key: {instructions['step_1']['url']}")
        print(f"   2. Set Environment Variable:")
        if os.name == 'nt':  # Windows
            print(f"      set GEMINI_API_KEY=your_api_key_here")
        else:  # Linux/Mac
            print(f"      export GEMINI_API_KEY=your_api_key_here")
        print(f"   3. Restart the application")
    
    print("="*80 + "\n")

if __name__ == "__main__":
    print_status_report()
    
    # Interactive setup if requested
    if len(sys.argv) > 1 and sys.argv[1] == "--setup":
        print("🛠️  INTERACTIVE SETUP MODE")
        print("-"*40)
        
        api_key = input("Enter your Gemini API key (or press Enter to skip): ").strip()
        if api_key:
            # Set for current session
            os.environ['GEMINI_API_KEY'] = api_key
            print("✅ API key set for current session")
            print("💡 To make permanent, add to your system environment variables")
            
            # Test the API key
            try:
                from gemini_integration import GeminiCottonAnalyzer
                test_analyzer = GeminiCottonAnalyzer(api_key)
                print("✅ API key verified successfully!")
            except Exception as e:
                print(f"❌ API key verification failed: {e}")
        else:
            print("⚠️  Skipping API key setup - limited functionality will be available")
        
        print("\n🎉 Setup complete! Run 'python app.py' to start the webapp.")
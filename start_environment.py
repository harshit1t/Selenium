"""
Helper script to start both Mock API server and open test page in browser
"""
import subprocess
import webbrowser
import time
import os

def main():
    print("=" * 60)
    print("UI Automation Test Environment Setup")
    print("=" * 60)
    
    # Start Mock API server
    print("\n🚀 Starting Mock API server...")
    api_process = subprocess.Popen(
        ["python", "mock_api/app.py"],
        shell=True
    )
    
    # Wait for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Open test page
    test_page_path = os.path.join(os.getcwd(), "test_page", "index.html")
    print(f"\n📄 Opening test page: {test_page_path}")
    webbrowser.open(f"file:///{test_page_path.replace(os.sep, '/')}")
    
    print("\n" + "=" * 60)
    print("✅ Environment ready!")
    print("=" * 60)
    print("\n📌 Mock API running at: http://localhost:5000")
    print("📌 Test page opened in your browser")
    print("\n💡 To run tests, open a new terminal and execute:")
    print("   pytest tests\\test_ui_automation.py -v --html=test-results\\report.html")
    print("\n⚠️  Press Ctrl+C to stop the API server")
    print("=" * 60)
    
    try:
        # Keep script running
        api_process.wait()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down API server...")
        api_process.terminate()
        print("✅ Server stopped")

if __name__ == "__main__":
    main()

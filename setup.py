import os
import subprocess
import sys

def main():
    print("🤖 ChatBot Setup - Gemini API Key Configuration")
    print("=" * 50)
    
    # Check if API key is already set
    current_key = os.getenv('GEMINI_API_KEY')
    if current_key and current_key != 'YOUR_API_KEY':
        print(f"✅ API Key already set: {current_key[:10]}...{current_key[-4:]}")
        choice = input("\nDo you want to change it? (y/n): ").lower()
        if choice != 'y':
            print("✅ Using existing API key. You can now run: python app.py")
            return
    
    print("\n📋 To get your Gemini API key:")
    print("1. Go to: https://makersuite.google.com/app/apikey")
    print("2. Sign in with your Google account")
    print("3. Click 'Create API Key'")
    print("4. Copy the generated key")
    
    print("\n" + "="*50)
    api_key = input("🔑 Paste your Gemini API key here: ").strip()
    
    if not api_key:
        print("❌ No API key provided. Setup cancelled.")
        return
    
    if not api_key.startswith('AIza'):
        print("⚠️  Warning: Gemini API keys usually start with 'AIza'. Are you sure this is correct?")
        confirm = input("Continue anyway? (y/n): ").lower()
        if confirm != 'y':
            print("❌ Setup cancelled.")
            return
    
    # Set the environment variable for current session
    os.environ['GEMINI_API_KEY'] = api_key
    
    print(f"\n✅ API Key set: {api_key[:10]}...{api_key[-4:]}")
    
    # Test the API key
    print("\n🧪 Testing API key...")
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Say 'Test successful' if you can read this.")
        print("✅ API test successful!")
        print(f"✅ Response: {response.text}")
        
        print("\n🎉 Setup complete! Your chatbot is ready to use.")
        print("\n📝 To run your chatbot:")
        print("1. Keep this terminal window open (it has the API key set)")
        print("2. Run: python app.py")
        print("3. Open your browser to: http://localhost:5000")
        
        # Ask if they want to start the app now
        start_now = input("\n🚀 Start the chatbot now? (y/n): ").lower()
        if start_now == 'y':
            print("\n🚀 Starting Flask app...")
            subprocess.run([sys.executable, 'app.py'])
        
    except Exception as e:
        print(f"❌ API test failed: {str(e)}")
        if "API_KEY_INVALID" in str(e):
            print("\n🔍 The API key appears to be invalid. Please check:")
            print("1. Make sure you copied the entire key correctly")
            print("2. Verify the key is active in Google AI Studio")
            print("3. Check if there are any usage restrictions")
        else:
            print(f"\n🔍 Error details: {e}")

if __name__ == "__main__":
    main()

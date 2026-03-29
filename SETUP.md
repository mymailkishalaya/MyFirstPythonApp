# 🚀 GETTING STARTED - SETUP INSTRUCTIONS

Welcome to your Price Checker App! Follow these steps to get started.

## Step 1: Install Python (⚠️ DO THIS FIRST if you haven't already)

Your app won't run without Python. Here's how to install it:

### For Windows:

1. Go to https://www.python.org/downloads/
2. Download the **Windows installer** (get the latest version like 3.11 or 3.12)
3. **Run the installer**
4. ⭐ **CRITICAL**: Check the box that says **"Add Python to PATH"** before clicking Install
5. Click **"Install Now"** and wait for it to complete
6. **Restart your computer after installation**

### Verify Installation:

After restarting:
1. Open VS Code (this window)
2. Open a new terminal: Press `Ctrl + `` (backtick key)
3. Type: `python --version`
4. You should see something like: `Python 3.11.7`

If this doesn't work, restart VS Code and try again.

---

## Step 2: Install Project Dependencies

Once Python is installed:

1. Open terminal in VS Code: `Ctrl + ``
2. Make sure you're in the Price Checker App folder (you should see the path showing "Price Checker App")
3. Run this command:
   ```
   pip install -r requirements.txt
   ```
4. Wait for it to complete (it will download streamlit, pandas, and other libraries)

---

## Step 3: Run the App

Once dependencies are installed:

1. In the VS Code terminal, run:
   ```
   streamlit run app.py
   ```

2. Your default browser will open with the app (or you'll see a URL like http://localhost:8501)

3. **Try it out!** Paste a product URL and click "Analyze"

---

## 🎯 Quick Tips

- **To stop the app**: Press `Ctrl + C` in the terminal
- **To restart**: Type `streamlit run app.py` again
- **If something breaks**: See the troubleshooting section below

---

## 🔧 Troubleshooting

### "python: command not found"
**Solution**: Python isn't in your PATH. Reinstall Python and make sure to check "Add Python to PATH"

### "ModuleNotFoundError: No module named 'streamlit'"
**Solution**: Run `pip install -r requirements.txt` again

### "Port 8501 is already in use"
**Solution**: Either close the other instance or run: `streamlit run app.py --server.port 8502`

### "Any other error?"
- Check that you're in the right folder (should end in "Price Checker App")
- Make sure Python is installed and in PATH
- Try restarting VS Code

---

## ✅ You're All Set!

Once you see the app in your browser, you're ready to use it. Try pasting different product URLs to see the comparison!

**Next steps:**
- Test the app with different URLs
- Try bookmarking products
- Explore the price charts
- Read the README.md for more features

Happy coding! 🎉

# Deployment Steps

## Option 1: Streamlit Cloud
1. Push the project to GitHub.
2. Create a new app on Streamlit Community Cloud.
3. Connect the GitHub repository.
4. Set the app path to app.py.
5. Add the required Python dependencies from requirements.txt.
6. Deploy and open the app.

## Option 2: Local deployment
1. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   streamlit run app.py
   ```

## Optional environment variables
If you want to use Alpha Vantage-style integration:
```bash
set ALPHA_VANTAGE_API_KEY=your_key
```

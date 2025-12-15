# EU Legal Copilot

## 1. Running the Project

### Windows 

#### Create and activate a virtual environment
```powershell
python -m venv venv
```
#### Activate it
```powershell
venv\Scripts\activate
```
#### Install dependencies
```powershell 
pip install -r requirements.txt
```

#### Run the streamlit app
```powershell 
python -m streamlit run frontend\streamlit_app.py
```

> Disclaimer 
> Don't forget to check if you have the env file

### Mac/Linux 

#### Create and activate a virtual environment
```bash
python3 -m venv venv

```

#### Activate it
```bash
source venv/bin/activate
```

#### Install dependencies
```bash
pip install -r requirements.txt
```

#### Run the Streamlit app
```bash
python -m streamlit run frontend/streamlit_app.py
```

> Disclaimer

> Make sure you have a .env file with the required environment variables (e.g. OpenAI API key).

# 🛍️ SmartShop AI - Intelligent Shopping Assistant

<div align="center">

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)
![React](https://img.shields.io/badge/react-18.3-blue.svg)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

**An AI-powered generative conversational shopping assistant that recommends products with affiliate tracking. Features a modern React frontend with glassmorphism design and a powerful Python backend.**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Architecture](#-architecture) • [Deployment](#-deployment)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Demo Screenshots](#-demo-screenshots)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [API Configuration](#-api-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Customization](#-customization)
- [Deployment](#-deployment)
- [Monetization](#-monetization)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**SmartShop AI** is a state-of-the-art conversational AI chatbot that revolutionizes online shopping experiences. It combines cutting-edge AI technology with a stunning glassmorphism UI to create an immersive shopping assistant.

### What Makes It Special?

- 🤖 **Natural Conversations** - Powered by GROQ's Llama 3.3 (70B parameters)
- 🎨 **Modern UI** - Deep violet theme with glassmorphism and animated effects
- 🛒 **Smart Recommendations** - Real-time product search with affiliate links
- 🎤 **Voice Support** - Speak your queries naturally
- 💰 **Monetization Ready** - Built-in affiliate link generation
- 📱 **Mobile Responsive** - Works beautifully on all devices

---

## ✨ Features

### 🎨 Frontend (React)

- **Glassmorphism Design** - Frosted glass containers with backdrop blur
- **Deep Violet Theme** - Obsidian gradient background with neon accents
- **Animated Smoke Effects** - Dynamic fog/smoke background animations
- **Product Cards** - Beautiful cards with images, ratings, and buy buttons
- **Voice Input** - Click-to-record microphone support
- **Chat History** - Persistent conversation tracking
- **Niche Selector** - Switch between different product categories
- **Responsive Layout** - Adapts to any screen size

### 🤖 Backend (Python + Flask)

- **Intelligent Chat** - Context-aware conversations with memory
- **Product Search** - Real-time Amazon product API integration
- **Price Extraction** - Automatically detects budget from natural language
- **Affiliate Links** - Generates tracked Amazon affiliate URLs
- **Voice Transcription** - Whisper-based speech-to-text
- **Session Management** - Multi-user support with session isolation
- **RESTful API** - Clean API for frontend integration

---

## 📸 Demo Screenshots

### Main Interface
![SmartShop AI Main UI](frontend/public/screenshots/main-ui.png)

---

## 🏗️ Architecture

### System Architecture

```
┌────────────────────────────────────────────────────────────┐
│                    Frontend (React + Vite)                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ Sidebar  │  │ChatArea  │  │ProductCard│  │InputBar │  │
│  └────┬─────┘  └────┬─────┘  └────┬──────┘  └────┬─────┘  │
│       │             │              │              │         │
│       └─────────────┴──────────────┴──────────────┘         │
│                          │                                   │
│                     Axios API Client                         │
└─────────────────────────┼──────────────────────────────────┘
                          │ HTTP/REST
┌─────────────────────────┼──────────────────────────────────┐
│                    Backend (Flask API)                       │
│                          │                                   │
│       ┌──────────────────┼──────────────────┐              │
│       │                  │                  │              │
│  ┌────▼─────┐    ┌──────▼────┐    ┌───────▼──────┐       │
│  │Shopping  │    │  Product  │    │Conversation  │       │
│  │Assistant │◄───┤  Engine   │◄───┤  Manager     │       │
│  └──────────┘    └───────────┘    └──────────────┘       │
└─────┬──────────────────┬──────────────────────────────────┘
      │                  │
      ▼                  ▼
┌────────────┐    ┌─────────────────┐
│ GROQ API   │    │  RapidAPI       │
│ - Llama    │    │  - Amazon Data  │
│ - Whisper  │    │  - Products     │
└────────────┘    └─────────────────┘
```

### Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18 + Vite | Modern UI framework |
| **Styling** | Tailwind CSS | Utility-first styling |
| **Animations** | Framer Motion | Smooth transitions |
| **Backend** | Flask + Python 3.10+ | RESTful API server |
| **AI/LLM** | GROQ (Llama 3.3 70B) | Conversational intelligence |
| **Voice** | Whisper + ElevenLabs | Speech recognition & synthesis |
| **Product API** | RapidAPI (Amazon) | Real-time product data |

---

## 🚀 Installation

### Quick Start (5 Minutes)

#### Step 1: Clone or Fork Repository

**Clone:**
```bash
git clone https://github.com/py428/smartshop-ai.git
cd smartshop-ai
```

**Or Fork on GitHub:**
- Click "Fork" button on GitHub
- Clone your fork:
  ```bash
  git clone https://github.com/YOUR-USERNAME/smartshop-ai.git
  cd smartshop-ai
  ```

#### Step 2: System Prerequisites

- **Python 3.10+**
- **Node.js 18+** and npm
- **FFmpeg** (for audio processing)

### System Dependencies

#### Windows (PowerShell)
```powershell
# Install FFmpeg from https://ffmpeg.org/download.html
# Add to PATH: C:\ffmpeg\bin
```

#### macOS
```bash
brew install ffmpeg portaudio
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install ffmpeg portaudio19-dev
```

### Backend Setup

**Automated (Windows):**
```bash
.\setup.ps1
```

**Manual Setup:**

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
```

---

## 🔑 API Configuration

### Required API Keys

Create a `.env` file in the project root:

```env
# AI & LLM (Required)
GROQ_API_KEY='your_groq_api_key_here'
ELEVEN_API_KEY='your_elevenlabs_api_key_here'

# Product Search (Optional - uses mock data without)
RAPIDAPI_KEY='your_rapidapi_key_here'
AMAZON_AFFILIATE_TAG='your-affiliate-tag-20'

# Application Settings
PRODUCT_NICHE='tech-gadgets'
MAX_CONVERSATION_HISTORY=10
ENABLE_VOICE_MODE=true
```

### Getting API Keys

#### 1. GROQ API (Required - Free)
- Visit [console.groq.com](https://console.groq.com/)
- Sign up and create an API key
- Free tier includes generous limits

#### 2. ElevenLabs API (Required - Free Tier Available)
- Visit [elevenlabs.io](https://elevenlabs.io/)
- Sign up and get API key
- Free: 10,000 characters/month

#### 3. RapidAPI (Optional - Recommended)
- Visit [rapidapi.com](https://rapidapi.com/)
- Subscribe to "Real-Time Amazon Data" API
- Free tier: 500 requests/month

#### 4. Amazon Associates (For Monetization)
- Join at [affiliate-program.amazon.com](https://affiliate-program.amazon.com/)
- Get your affiliate tag (e.g., `yourname-20`)

---

## 💻 Usage

### Development Mode

**Terminal 1 - Backend API:**
```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Run Flask API
python api.py
```
Backend runs at: `http://localhost:5000`

**Terminal 2 - Frontend:**
```bash
# Navigate to frontend
cd frontend

# Start dev server
npm run dev
```
Frontend runs at: `http://localhost:3000`

### Testing Without RapidAPI

The system includes mock product data. You can test the full UI with just GROQ and ElevenLabs APIs:

```env
GROQ_API_KEY='your_groq_key'
ELEVEN_API_KEY='your_eleven_key'
# RAPIDAPI_KEY not required - will use mock data
```

### Alternative: Gradio UI (Legacy)

Run the original Gradio interface:
```bash
python app.py
```
Access at: `http://localhost:7860`

---

## 📁 Project Structure

```
smartshop-ai/
├── backend (Python)
│   ├── api.py                    # Flask RESTful API
│   ├── app.py                    # Gradio UI (alternative)
│   ├── shopping_assistant.py     # AI conversation engine
│   ├── product_engine.py         # Product search & links
│   ├── conversation_manager.py   # State management
│   ├── voice_customer.py         # Speech-to-text
│   ├── voice_ai.py              # Text-to-speech
│   ├── config.py                 # Configuration
│   ├── requirements.txt          # Python dependencies
│   └── .env                      # API keys (not in git)
│
├── frontend (React)
│   ├── src/
│   │   ├── components/
│   │   │   ├── Sidebar.jsx       # History & niche selector
│   │   │   ├── ChatArea.jsx      # Message display
│   │   │   ├── MessageBubble.jsx # Individual messages
│   │   │   ├── ProductCard.jsx   # Product display
│   │   │   └── InputBar.jsx      # Text & voice input
│   │   ├── services/
│   │   │   └── chatService.js    # API integration
│   │   ├── App.jsx               # Main component
│   │   ├── main.jsx              # Entry point
│   │   └── index.css             # Global styles
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
│
├── .gitignore
├── LICENSE
└── README.md                      # This file
```

---

## 🎨 Customization

### Change Product Niche

Edit `.env`:
```env
PRODUCT_NICHE='sneakers'  # or 'fashion', 'home', 'sports', etc.
```

The AI's expertise automatically adapts!

### Customize UI Theme

Edit `frontend/tailwind.config.js`:
```js
colors: {
  'deep-violet': {
    // Your custom color palette
  }
}
```

### Modify AI Personality

Edit `shopping_assistant.py` → `_build_system_prompt()`:
```python
base_personality = """
You are [Your Custom Name], a [your personality]...
"""
```

### Add Product Sources

Edit `product_engine.py` and add new search methods:
```python
def search_products_custom(self, query: str):
    # Your custom API integration
    pass
```

---

## 🌐 Deployment

### 🚀 Quick Deploy Guide

#### Option 1: Deploy Both (Frontend + Backend)

**Using Railway (Easiest - Free Tier)**

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/py428/smartshop-ai.git
   git push -u origin main
   ```

2. **Deploy Backend:**
   - Go to [railway.app](https://railway.app)
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Add environment variables:
     ```
     GROQ_API_KEY=your_key
     ELEVEN_API_KEY=your_key
     RAPIDAPI_KEY=your_key
     AMAZON_AFFILIATE_TAG=your-tag-20
     ```
   - Railway will auto-detect `api.py` and deploy
   - Copy your backend URL (e.g., `https://smartshop-ai.railway.app`)

3. **Deploy Frontend:**
   - Create another Railway service
   - Select same GitHub repo
   - Set root directory to `/frontend`
   - Add environment variable:
     ```
     VITE_API_URL=https://your-backend-url.railway.app/api
     ```
   - Deploy!

**Using Vercel + Railway**

1. **Backend on Railway** (same as above)

2. **Frontend on Vercel:**
   ```bash
   cd frontend
   vercel --prod
   ```
   - Set environment variable in Vercel dashboard:
     ```
     VITE_API_URL=https://your-backend-url.railway.app/api
     ```

#### Option 2: Deploy to Heroku

**Backend:**
```bash
# Login to Heroku
heroku login

# Create app
heroku create smartshop-ai-backend

# Add buildpack
heroku buildpacks:add heroku/python

# Set environment variables
heroku config:set GROQ_API_KEY=your_key
heroku config:set ELEVEN_API_KEY=your_key
heroku config:set RAPIDAPI_KEY=your_key
heroku config:set AMAZON_AFFILIATE_TAG=your-tag-20

# Deploy
git push heroku main
```

**Frontend:**
```bash
cd frontend
npm run build
# Deploy to Vercel or Netlify
vercel --prod
```

#### Option 3: Deploy Using Docker

**Build and Run:**
```bash
# Build image
docker build -t smartshop-ai .

# Run container
docker run -p 5000:5000 --env-file .env smartshop-ai
```

**Deploy to Cloud:**
- Push to Docker Hub
- Deploy on AWS ECS, Google Cloud Run, or Azure Container Instances

#### Option 4: Deploy Frontend Only (Use GitHub as Demo)

If you want to showcase the UI without backend:

1. **Modify frontend to use mock data:**
   - Edit `frontend/src/services/chatService.js`
   - Add mock responses for demo

2. **Deploy to GitHub Pages:**
   ```bash
   cd frontend
   npm run build
   # Follow GitHub Pages deployment guide
   ```

3. **Or Deploy to Netlify:**
   ```bash
   cd frontend
   npm run build
   netlify deploy --prod --dir=dist
   ```

### 📱 Can You Use the App from GitHub?

**Yes, but with limitations:**

#### Running Locally from GitHub:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/py428/smartshop-ai.git
   cd smartshop-ai
   ```

2. **Setup and run:**
   ```bash
   # Windows
   .\setup.ps1
   
   # Or manually:
   pip install -r requirements.txt
   cd frontend && npm install
   
   # Run backend (Terminal 1)
   python api.py
   
   # Run frontend (Terminal 2)
   cd frontend && npm run dev
   ```

#### Using GitHub Codespaces (Cloud Development):

1. Open your repo on GitHub
2. Click "Code" → "Codespaces" → "Create codespace"
3. Wait for environment to setup
4. Run:
   ```bash
   pip install -r requirements.txt
   cd frontend && npm install
   python api.py &
   cd frontend && npm run dev
   ```
5. Codespaces will give you a URL to access the app

#### Using as a Template:

- Make your repo public
- Others can click "Use this template" to create their own copy
- They'll need their own API keys to run it

### 🔒 Environment Variables for Production

When deploying, set these environment variables in your hosting platform:

```env
# Required
GROQ_API_KEY=your_groq_api_key
ELEVEN_API_KEY=your_elevenlabs_api_key

# Optional but recommended
RAPIDAPI_KEY=your_rapidapi_key
AMAZON_AFFILIATE_TAG=your-affiliate-tag-20
PRODUCT_NICHE=tech-gadgets

# Frontend (only if separate deployment)
VITE_API_URL=https://your-backend-url.com/api
```

### ⚙️ Production Configuration

**Backend (Flask):**
- Remove `debug=True` from `api.py` for production
- Use a production WSGI server (Gunicorn/Waitress)
- Enable HTTPS
- Set up proper CORS origins

**Frontend (React):**
- Build optimizes automatically: `npm run build`
- Vite creates optimized production bundle in `dist/`
- Deploy the `dist/` folder

### 🔍 Troubleshooting Deployment

**Backend won't start:**
- Check if all environment variables are set
- Verify Python version (3.10+)
- Check logs for missing dependencies

**Frontend can't connect to backend:**
- Verify `VITE_API_URL` is correct
- Check CORS settings in `api.py`
- Ensure backend is accessible from frontend URL

**API rate limits:**
- Use caching for product searches
- Implement request queuing
- Monitor your API usage

### 💰 Cost Estimation

| Platform | Backend | Frontend | Total/Month |
|----------|---------|----------|-------------|
| Railway | Free tier | Free tier | $0 |
| Vercel + Railway | Free tier | Free | $0 |
| Heroku | $7 (Eco) | $0 (Netlify) | $7 |
| AWS/GCP | ~$10-20 | ~$0-5 | $10-25 |

**Note:** Free tiers have limitations (sleep after inactivity, limited hours, etc.)

---

## 💰 Monetization

### How It Works

1. User asks for product recommendations
2. AI searches and finds relevant products
3. System generates affiliate links with your tag
4. User clicks "Buy Now" → Redirects to Amazon
5. You earn commission (1-10% depending on category)

### Setup Amazon Associates

1. Join [Amazon Associates Program](https://affiliate-program.amazon.com/)
2. Get your affiliate tag (e.g., `yourname-20`)
3. Add to `.env`: `AMAZON_AFFILIATE_TAG='yourname-20'`
4. All product links automatically include your tag

### Revenue Potential

Based on 5% conversion rate and $30 average commission:

| Daily Users | Monthly Revenue |
|------------|----------------|
| 100 | $50-200 |
| 1,000 | $500-2,000 |
| 10,000 | $5,000-20,000 |

### Optimization Tips

- Focus on high-commission categories (electronics, luxury)
- Target high-intent keywords
- Provide genuine value (better conversion rates)
- Use email capture for retargeting
- A/B test conversation styles

---

## 🤝 Contributing

We welcome contributions! Here's how:

### Ways to Contribute

- 🐛 Bug fixes
- ✨ New features
- 📚 Documentation improvements
- 🎨 UI/UX enhancements
- 🌐 Additional API integrations
- 🌍 Translations

### Development Setup

```bash
# Fork and clone
git clone https://github.com/py428/smartshop-ai.git

# Create feature branch
git checkout -b feature/amazing-feature

# Make changes and commit
git commit -m "Add amazing feature"

# Push and create PR
git push origin feature/amazing-feature
```

### Code Style

- Follow PEP 8 for Python
- Use ESLint/Prettier for JavaScript
- Add docstrings and comments
- Write tests for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Commercial Use

✅ Free for personal and commercial use  
✅ Modify and distribute  
✅ Use for affiliate income  
⚠️ Must comply with Amazon Associates policies  
⚠️ Include FTC disclosure for affiliate links

---

## 🙏 Acknowledgments

### Technologies

- [GROQ](https://groq.com/) - Lightning-fast LLM inference
- [Meta AI](https://ai.meta.com/) - Llama 3.3 language model
- [ElevenLabs](https://elevenlabs.io/) - Premium voice synthesis
- [React](https://react.dev/) - UI library
- [Tailwind CSS](https://tailwindcss.com/) - Styling framework
- [Framer Motion](https://www.framer.com/motion/) - Animation library
- [Flask](https://flask.palletsprojects.com/) - Web framework

### Inspiration

Built for the open-source community with love ❤️

---

## 📞 Support

- 📖 [Frontend Documentation](./frontend/README.md)
- 🐛 [Report Issues](https://github.com/py428/smartshop-ai/issues)
- 💬 [Discussions](https://github.com/py428/smartshop-ai/discussions)
- ⭐ Star this repo to stay updated

---

## 🗺️ Roadmap

### Version 2.0 (Coming Soon)
- [ ] User authentication and saved profiles
- [ ] Price tracking and alerts
- [ ] Multi-language support
- [ ] Chrome extension
- [ ] Mobile app (React Native)
- [ ] Admin dashboard with analytics

### Future Ideas
- [ ] Integration with Stripe for direct checkout
- [ ] ML-based recommendation engine
- [ ] Social sharing features
- [ ] Comparison tables
- [ ] Wishlist functionality

---

<div align="center">

### 🌟 Built with ❤️ for the Open Source Community

**[⬆ Back to Top](#-smartshop-ai---intelligent-shopping-assistant)**

If you find this project helpful, please consider giving it a star ⭐

</div>

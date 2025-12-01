# SmartShop AI Frontend

Modern React frontend for SmartShop AI with glassmorphism design and deep violet theme.

## Quick Setup

### Install Dependencies

```bash
cd frontend
npm install
```

### Development Server

```bash
npm run dev
```

The frontend will start at `http://localhost:3000`

### Build for Production

```bash
npm run build
```

## Features

- 🎨 Glassmorphism UI with deep violet theme
- 💬 Real-time chat interface
- 🛍️ Beautiful product cards with affiliate links
- 🎤 Voice input support
- 📱 Fully responsive design
- ✨ Smooth animations with Framer Motion
- 🌫️ Animated fog/smoke background effects

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Framer Motion** - Animations
- **Axios** - API requests
- **Lucide React** - Icons

## Environment Variables

Create a `.env` file in the frontend directory:

```env
VITE_API_URL=http://localhost:5000/api
```

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Sidebar.jsx          # Chat history & niche selector
│   │   ├── ChatArea.jsx         # Main chat display
│   │   ├── MessageBubble.jsx    # Individual message component
│   │   ├── ProductCard.jsx      # Product display card
│   │   └── InputBar.jsx         # Text & voice input
│   ├── services/
│   │   └── chatService.js       # API integration
│   ├── App.jsx                  # Main app component
│   ├── main.jsx                 # Entry point
│   └── index.css                # Global styles
├── public/
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## API Integration

The frontend connects to the Flask backend API at `http://localhost:5000/api`

### Endpoints Used

- `POST /api/chat` - Send chat messages
- `POST /api/voice` - Upload voice recordings
- `POST /api/clear` - Clear session
- `GET /api/health` - Health check

## Customization

### Change Color Theme

Edit `tailwind.config.js`:

```js
colors: {
  'deep-violet': { /* your colors */ },
  'obsidian': { /* your colors */ }
}
```

### Modify Animations

Edit `src/index.css` for background effects and `src/components/*.jsx` for Framer Motion animations.

## Deployment

### Deploy to Vercel

```bash
npm run build
vercel --prod
```

### Deploy to Netlify

```bash
npm run build
netlify deploy --prod --dir=dist
```

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)

Note: Voice input requires HTTPS in production.

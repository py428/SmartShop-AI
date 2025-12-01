"""
SmartShop AI - Flask API Backend
RESTful API for React frontend integration
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import logging
from werkzeug.utils import secure_filename
import tempfile

# Import our custom modules
from shopping_assistant import ShoppingAssistant
from product_engine import ProductEngine
from conversation_manager import ConversationManager

# Try importing voice module (optional)
try:
    from voice_customer import transcribe_with_groq
    VOICE_ENABLED = True
except ImportError:
    VOICE_ENABLED = False
    logging.warning("Voice module not available - voice features disabled")

load_dotenv()
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Initialize components
assistants = {}  # Store assistant instances per session
product_engine = ProductEngine()

def get_or_create_assistant(session_id='default', niche='tech-gadgets'):
    """Get or create assistant instance for session"""
    if session_id not in assistants:
        assistants[session_id] = {
            'assistant': ShoppingAssistant(niche=niche),
            'conversation': ConversationManager()
        }
    return assistants[session_id]

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages from frontend"""
    try:
        data = request.json
        message = data.get('message', '')
        niche = data.get('niche', 'tech-gadgets')
        session_id = data.get('session_id', 'default')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Get assistant for this session
        session = get_or_create_assistant(session_id, niche)
        assistant = session['assistant']
        conversation = session['conversation']
        
        # Add user message
        conversation.add_message('user', message)
        
        # Check if we should search for products
        should_search = assistant.should_search_products(
            message,
            conversation.get_chat_history()
        )
        
        products = []
        if should_search:
            # Extract price range
            min_price, max_price = product_engine.extract_price_from_query(message)
            
            if min_price or max_price:
                conversation.set_budget(min_price, max_price)
            
            # Search for products
            raw_products = product_engine.search_products_amazon(
                query=message,
                max_results=3,
                min_price=min_price,
                max_price=max_price
            )
            
            # Track search
            conversation.add_search(message, len(raw_products))
            
            # Generate personalized recommendation
            user_context = f"User query: {message}\n{conversation.get_context_summary()}"
            intro_message = assistant.generate_product_presentation(raw_products, user_context)
            
            # Format products for frontend
            products = [{
                'title': p.get('title', 'Unknown Product'),
                'image': p.get('image', ''),
                'price': p.get('price', 0),
                'rating': p.get('rating', 0),
                'reviews': p.get('reviews', 0),
                'link': p.get('affiliate_link', '#'),
                'features': p.get('features', [])
            } for p in raw_products]
            
            response_message = intro_message
            
            # Track viewed products
            for product in raw_products:
                conversation.add_viewed_product(product)
        else:
            # Regular conversation
            response_message = assistant.chat(
                message,
                conversation.get_chat_history()
            )
        
        # Add assistant response
        conversation.add_message('assistant', response_message)
        
        return jsonify({
            'message': response_message,
            'products': products,
            'context': conversation.get_context_summary()
        })
    
    except Exception as e:
        logging.error(f"Error in chat endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/voice', methods=['POST'])
def voice():
    """Handle voice input from frontend"""
    if not VOICE_ENABLED:
        return jsonify({'error': 'Voice features not enabled'}), 503
    
    try:
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400
        
        audio_file = request.files['audio']
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.webm') as tmp:
            audio_file.save(tmp.name)
            tmp_path = tmp.name
        
        try:
            # Transcribe audio
            groq_key = os.getenv("GROQ_API_KEY")
            transcript = transcribe_with_groq(
                stt_model="whisper-large-v3",
                audio_filepath=tmp_path,
                GROQ_API_KEY=groq_key
            )
            
            return jsonify({
                'transcript': transcript,
                'success': True
            })
        finally:
            # Clean up temp file
            os.unlink(tmp_path)
    
    except Exception as e:
        logging.error(f"Error in voice endpoint: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/clear', methods=['POST'])
def clear_session():
    """Clear session data"""
    try:
        data = request.json
        session_id = data.get('session_id', 'default')
        
        if session_id in assistants:
            assistants[session_id]['conversation'].clear_conversation()
        
        return jsonify({'success': True})
    
    except Exception as e:
        logging.error(f"Error clearing session: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'SmartShop AI API',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 SmartShop AI - API Server Starting")
    print("="*60)
    print(f"📍 Running on: http://localhost:5000")
    print(f"🔑 API Keys Configured:")
    print(f"   - GROQ: {'✅' if os.getenv('GROQ_API_KEY') else '❌'}")
    print(f"   - RapidAPI: {'✅' if os.getenv('RAPIDAPI_KEY') else '⚠️  (Using mock data)'}")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

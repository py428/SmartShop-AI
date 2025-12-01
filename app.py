"""
SmartShop AI - Main Application
Modern Gradio UI for Conversational Affiliate Marketing Chatbot
"""

from dotenv import load_dotenv
load_dotenv()

import os
import gradio as gr
from typing import List, Tuple
import logging

# Import our custom modules
from shopping_assistant import ShoppingAssistant
from product_engine import ProductEngine
from conversation_manager import ConversationManager
from voice_customer import transcribe_with_groq
from voice_ai import text_to_speech_with_elevenlabs

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Initialize core components
assistant = ShoppingAssistant(niche=os.getenv('PRODUCT_NICHE', 'tech-gadgets'))
product_engine = ProductEngine()
conversation_manager = ConversationManager()


def process_message(user_message: str, chat_history: List) -> Tuple[List, str]:
    """
    Process user message and generate response with optional product recommendations
    
    Args:
        user_message: User's text input
        chat_history: Current chat history (list of tuples)
        
    Returns:
        Updated chat history and context summary
    """
    
    if not user_message or not user_message.strip():
        return chat_history, conversation_manager.get_context_summary()
    
    try:
        # Add user message to conversation
        conversation_manager.add_message('user', user_message)
        
        # Check if we should search for products
        should_search = assistant.should_search_products(
            user_message, 
            conversation_manager.get_chat_history()
        )
        
        if should_search:
            # Extract price range from query
            min_price, max_price = product_engine.extract_price_from_query(user_message)
            
            # Update budget if found
            if min_price or max_price:
                conversation_manager.set_budget(min_price, max_price)
            
            # Search for products
            products = product_engine.search_products_amazon(
                query=user_message,
                max_results=3,
                min_price=min_price,
                max_price=max_price
            )
            
            # Track the search
            conversation_manager.add_search(user_message, len(products))
            
            # Generate personalized recommendation
            user_context = f"User query: {user_message}\n{conversation_manager.get_context_summary()}"
            intro_message = assistant.generate_product_presentation(products, user_context)
            
            # Format products
            product_cards = product_engine.format_product_comparison(products)
            
            # Combine response
            full_response = f"{intro_message}\n\n{product_cards}"
            
            # Track viewed products
            for product in products:
                conversation_manager.add_viewed_product(product)
        
        else:
            # Regular conversation (no product search)
            full_response = assistant.chat(
                user_message,
                conversation_manager.get_chat_history()
            )
        
        # Add assistant response to conversation
        conversation_manager.add_message('assistant', full_response)
        
        # Update chat history for display
        chat_history.append((user_message, full_response))
        
        return chat_history, conversation_manager.get_context_summary()
    
    except Exception as e:
        logging.error(f"Error processing message: {e}")
        error_response = "I'm having trouble processing that. Could you try rephrasing your question?"
        chat_history.append((user_message, error_response))
        return chat_history, conversation_manager.get_context_summary()


def process_voice_input(audio_path: str, chat_history: List) -> Tuple[List, str, str]:
    """
    Process voice input from user
    
    Args:
        audio_path: Path to recorded audio file
        chat_history: Current chat history
        
    Returns:
        Updated chat history, context summary, and transcribed text
    """
    
    if not audio_path:
        return chat_history, conversation_manager.get_context_summary(), ""
    
    try:
        # Transcribe audio
        groq_key = os.getenv("GROQ_API_KEY")
        transcribed_text = transcribe_with_groq(
            stt_model="whisper-large-v3",
            audio_filepath=audio_path,
            GROQ_API_KEY=groq_key
        )
        
        # Process the transcribed message
        chat_history, context = process_message(transcribed_text, chat_history)
        
        return chat_history, context, transcribed_text
    
    except Exception as e:
        logging.error(f"Error processing voice input: {e}")
        return chat_history, conversation_manager.get_context_summary(), f"Error: {str(e)}"


def clear_conversation():
    """Clear the conversation and reset state"""
    
    conversation_manager.clear_conversation()
    return [], conversation_manager.get_context_summary(), ""


def export_conversation():
    """Export conversation to JSON file"""
    
    filename = f"conversation_{conversation_manager.session_start.strftime('%Y%m%d_%H%M%S')}.json"
    conversation_manager.export_session(filename)
    return f"✅ Conversation exported to {filename}"


# Build the Gradio UI
with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="cyan",
        neutral_hue="slate",
    ),
    css="""
        .gradio-container {
            max-width: 1200px !important;
        }
        .chatbot {
            height: 600px !important;
        }
        .header {
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .context-box {
            background: #f0f4ff;
            padding: 10px;
            border-radius: 5px;
            margin: 10px 0;
        }
    """
) as app:
    
    # Header
    gr.HTML("""
        <div class="header">
            <h1>🛍️ SmartShop AI</h1>
            <p style="font-size: 18px; margin: 10px 0;">
                Your Intelligent Shopping Assistant
            </p>
            <p style="font-size: 14px; opacity: 0.9;">
                Tell me what you're looking for, and I'll help you find the perfect products!
            </p>
        </div>
    """)
    
    with gr.Row():
        with gr.Column(scale=2):
            # Main chatbot interface
            chatbot = gr.Chatbot(
                value=[],
                label="Chat with Alex, Your Shopping Assistant",
                height=600,
                avatar_images=(
                    "https://api.dicebear.com/7.x/avataaars/svg?seed=User",
                    "https://api.dicebear.com/7.x/bottts/svg?seed=Alex"
                ),
                bubble_full_width=False,
            )
            
            # Input section
            with gr.Row():
                text_input = gr.Textbox(
                    placeholder="Ask me anything about products... (e.g., 'I need wireless earbuds under $200')",
                    label="Your Message",
                    scale=4,
                    lines=2
                )
                send_btn = gr.Button("Send 💬", variant="primary", scale=1)
            
            with gr.Row():
                audio_input = gr.Audio(
                    sources=["microphone"],
                    type="filepath",
                    label="🎤 Or speak your question",
                    scale=3
                )
                voice_btn = gr.Button("Process Voice 🎙️", variant="secondary", scale=1)
            
            # Voice transcription display
            transcription_output = gr.Textbox(
                label="Voice Transcription",
                interactive=False,
                visible=True
            )
        
        with gr.Column(scale=1):
            # Context and controls
            gr.Markdown("### 📊 Session Info")
            
            context_display = gr.Textbox(
                label="Current Context",
                value=conversation_manager.get_context_summary(),
                interactive=False,
                lines=4
            )
            
            gr.Markdown("### 🎯 Quick Actions")
            
            clear_btn = gr.Button("🗑️ Clear Conversation", variant="secondary")
            export_btn = gr.Button("💾 Export Chat", variant="secondary")
            export_status = gr.Textbox(label="Export Status", interactive=False, visible=False)
            
            gr.Markdown("""
                ### 💡 Tips
                - Specify your budget for better recommendations
                - Mention your use case (work, gaming, fitness, etc.)
                - Ask about comparisons between products
                - Request specific features you need
                
                ### 🔗 Affiliate Disclosure
                This chatbot includes affiliate links. We may earn a commission 
                from purchases made through these links at no extra cost to you.
            """)
    
    # Example queries
    gr.Examples(
        examples=[
            ["I need wireless earbuds for working out under $150"],
            ["What's the best laptop for programming under $1000?"],
            ["Show me smartwatches with good battery life around $300"],
            ["I'm looking for noise-cancelling headphones, what do you recommend?"],
            ["Gaming keyboard under $100 with RGB lighting"],
        ],
        inputs=text_input,
        label="💬 Try these example queries"
    )
    
    # Event handlers
    send_btn.click(
        fn=process_message,
        inputs=[text_input, chatbot],
        outputs=[chatbot, context_display]
    ).then(
        fn=lambda: "",
        outputs=[text_input]
    )
    
    text_input.submit(
        fn=process_message,
        inputs=[text_input, chatbot],
        outputs=[chatbot, context_display]
    ).then(
        fn=lambda: "",
        outputs=[text_input]
    )
    
    voice_btn.click(
        fn=process_voice_input,
        inputs=[audio_input, chatbot],
        outputs=[chatbot, context_display, transcription_output]
    )
    
    clear_btn.click(
        fn=clear_conversation,
        outputs=[chatbot, context_display, transcription_output]
    )
    
    export_btn.click(
        fn=export_conversation,
        outputs=[export_status]
    ).then(
        fn=lambda: gr.update(visible=True),
        outputs=[export_status]
    )
    
    # Footer
    gr.HTML("""
        <div style="text-align: center; padding: 20px; color: #666; font-size: 12px;">
            <p>
                Powered by GROQ AI (Llama 3.3) | Voice by ElevenLabs | 
                Built with Gradio | Product data via RapidAPI
            </p>
            <p>
                <a href="https://github.com/py428/smartshop-ai" target="_blank">
                    ⭐ Star on GitHub
                </a>
            </p>
        </div>
    """)


if __name__ == "__main__":
    print("\n" + "="*60)
    print("🛍️  SmartShop AI - Starting Application")
    print("="*60)
    print(f"📍 Niche: {os.getenv('PRODUCT_NICHE', 'tech-gadgets')}")
    print(f"🤖 LLM Model: {assistant.model}")
    print(f"🔑 API Keys Configured:")
    print(f"   - GROQ: {'✅' if os.getenv('GROQ_API_KEY') else '❌'}")
    print(f"   - ElevenLabs: {'✅' if os.getenv('ELEVEN_API_KEY') else '❌'}")
    print(f"   - RapidAPI: {'✅' if os.getenv('RAPIDAPI_KEY') and os.getenv('RAPIDAPI_KEY') != 'your_rapidapi_key_here' else '⚠️  (Using mock data)'}")
    print("="*60 + "\n")
    
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        debug=True
    )

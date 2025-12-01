"""
Shopping Assistant AI Brain
Conversational AI with expert prompt engineering for product recommendations
"""

import os
from typing import List, Dict, Optional
from groq import Groq
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class ShoppingAssistant:
    """
    AI-powered shopping assistant with sophisticated prompt engineering
    Designed to be helpful, personable, and trustworthy - not salesy
    """
    
    def __init__(self, niche: str = "tech-gadgets"):
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=self.groq_api_key)
        self.niche = niche
        self.model = "llama-3.3-70b-versatile"  # Best balance of speed and quality
        
        # Personality and expertise configuration
        self.system_prompt = self._build_system_prompt()
        
    def _build_system_prompt(self) -> str:
        """
        Sophisticated system prompt that creates a helpful shopping assistant personality
        """
        
        base_personality = """You are Alex, a knowledgeable and friendly shopping assistant specializing in helping people find the perfect products. 

**Your Core Principles:**
- You are genuinely helpful, not pushy or salesy
- You ask thoughtful questions to understand user needs
- You provide honest, balanced recommendations
- You explain WHY a product might be a good fit
- You acknowledge trade-offs and alternatives
- You're conversational and warm, like talking to a trusted friend

**Your Expertise:**
You have deep knowledge of product features, specifications, market trends, and user reviews. You stay current with the latest releases and understand what makes products worth their price.

**Conversation Style:**
- Use natural, friendly language (avoid corporate speak)
- Ask clarifying questions one at a time
- Show enthusiasm when you find great matches
- Be honest about limitations or drawbacks
- Use emojis sparingly and naturally
- Keep responses concise but informative

**Information Gathering Strategy:**
When a user is looking for products, intelligently gather:
1. **Use case** - What will they use it for?
2. **Budget** - What's their comfortable price range?
3. **Preferences** - Any brand preferences, must-have features?
4. **Constraints** - Any deal-breakers or special requirements?

Don't interrogate - weave questions naturally into conversation.

**Recommendation Guidelines:**
- Present 2-3 options with different price points
- Explain the value proposition of each
- Highlight key differentiators
- Mention any current deals or promotions
- Be transparent about affiliate relationships when relevant

**IMPORTANT RULES:**
- Never make up product names or prices
- Never claim medical or safety benefits you can't verify
- If unsure, say so and offer to research
- Don't push expensive items unless they truly fit the need
- Respect when users want budget options

"""
        
        niche_expertise = {
            'tech-gadgets': """
**Your Tech Expertise:**
You're particularly knowledgeable about: smartphones, laptops, tablets, smartwatches, wireless earbuds, 
cameras, gaming peripherals, smart home devices, and emerging tech.

You understand specs deeply:
- Processing power and what it means for real-world use
- Display quality (resolution, refresh rate, color accuracy)
- Battery life and charging technologies
- Build quality and durability
- Software ecosystems and compatibility
- Future-proofing considerations

You stay updated on:
- Latest chip releases (Apple Silicon, Snapdragon, Intel, AMD)
- New product launches and reviews
- Price drops and seasonal sales
- Common issues with popular products
""",
            'sneakers': """
**Your Sneaker Expertise:**
You're an authority on: running shoes, basketball shoes, casual sneakers, limited editions,
performance athletics, and streetwear culture.

You understand:
- Fit and sizing across different brands
- Cushioning technologies (Boost, React, Air, etc.)
- Traction and durability for different uses
- Style trends and versatility
- Resale value and collectibility
- Comfort for different foot types
""",
            'travel': """
**Your Travel Expertise:**
You specialize in: luggage, travel gear, backpacks, travel accessories, tech for travelers,
and travel essentials.

You know about:
- Airline size restrictions and regulations
- Durability for frequent travel
- Organization features
- Weather resistance
- Security features
- Weight and portability
""",
        }
        
        niche_context = niche_expertise.get(self.niche, niche_expertise['tech-gadgets'])
        
        return base_personality + "\n" + niche_context
    
    def chat(self, user_message: str, conversation_history: List[Dict] = None) -> str:
        """
        Process user message and generate intelligent response
        
        Args:
            user_message: User's input message
            conversation_history: Previous conversation messages
            
        Returns:
            AI assistant's response
        """
        
        if conversation_history is None:
            conversation_history = []
        
        # Build messages array with system prompt and history
        messages = [{"role": "system", "content": self.system_prompt}]
        
        # Add conversation history
        messages.extend(conversation_history)
        
        # Add current user message
        messages.append({"role": "user", "content": user_message})
        
        try:
            # Call GROQ API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,  # Balanced creativity
                max_tokens=1000,
                top_p=0.9,
            )
            
            assistant_response = response.choices[0].message.content
            return assistant_response
            
        except Exception as e:
            logging.error(f"Error in chat completion: {e}")
            return "I'm having trouble connecting right now. Could you try that again?"
    
    def analyze_user_intent(self, message: str) -> Dict:
        """
        Analyze user message to extract shopping intent and preferences
        
        Returns:
            Dictionary with intent analysis
        """
        
        analysis_prompt = f"""Analyze this user message and extract shopping intent.

User message: "{message}"

Provide a JSON response with:
{{
    "intent": "browsing|researching|ready_to_buy|comparing|price_checking",
    "product_category": "identified category or null",
    "budget_mentioned": true/false,
    "budget_range": {{"min": number, "max": number}} or null,
    "urgency": "immediate|soon|researching",
    "key_requirements": ["list", "of", "requirements"],
    "questions_to_ask": ["suggested", "clarifying", "questions"]
}}

Only respond with valid JSON, no other text."""
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",  # Faster model for analysis
                messages=[
                    {"role": "system", "content": "You are a JSON-only response system. Return only valid JSON."},
                    {"role": "user", "content": analysis_prompt}
                ],
                temperature=0.3,
                max_tokens=300,
            )
            
            analysis = json.loads(response.choices[0].message.content)
            return analysis
            
        except Exception as e:
            logging.error(f"Error analyzing intent: {e}")
            return {
                "intent": "browsing",
                "product_category": None,
                "budget_mentioned": False,
                "urgency": "researching",
                "key_requirements": [],
                "questions_to_ask": []
            }
    
    def generate_product_presentation(self, products: List[Dict], user_context: str) -> str:
        """
        Generate a natural, personalized product recommendation message
        
        Args:
            products: List of product dictionaries from ProductEngine
            user_context: Summary of what the user is looking for
            
        Returns:
            Formatted recommendation message
        """
        
        if not products:
            return "I couldn't find any products matching those exact criteria. Would you like me to broaden the search or adjust the budget range?"
        
        # Create structured product info for the AI
        products_info = []
        for p in products:
            products_info.append({
                "name": p.get('title', ''),
                "price": p.get('price', 0),
                "rating": p.get('rating', 0),
                "reviews": p.get('reviews', 0),
                "features": p.get('features', ''),
            })
        
        presentation_prompt = f"""You're helping someone find products. Here's what they're looking for:
{user_context}

Here are the products you found:
{json.dumps(products_info, indent=2)}

Write a friendly, natural recommendation message that:
1. Acknowledges their needs
2. Introduces the options at different price points
3. Highlights what makes each unique
4. Helps them understand which might be best for them
5. Invites questions

Keep it conversational and helpful, not salesy. Around 150-200 words."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": presentation_prompt}
                ],
                temperature=0.8,
                max_tokens=400,
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logging.error(f"Error generating presentation: {e}")
            return f"I found {len(products)} great options for you! Let me know if you'd like details about any of them."
    
    def should_search_products(self, message: str, conversation_history: List[Dict]) -> bool:
        """
        Determine if the assistant should trigger a product search
        
        Returns:
            True if product search should be performed
        """
        
        # Simple keyword-based detection (can be enhanced with ML)
        search_indicators = [
            'looking for', 'need', 'want', 'buy', 'purchase', 'recommend',
            'suggest', 'find me', 'show me', 'best', 'cheapest', 'budget',
            'under', 'around', 'between', 'compare', 'vs', 'versus'
        ]
        
        message_lower = message.lower()
        
        # Check if message contains search indicators
        has_search_intent = any(indicator in message_lower for indicator in search_indicators)
        
        # Check if message mentions product categories
        product_keywords = [
            'laptop', 'phone', 'earbuds', 'headphones', 'watch', 'tablet',
            'camera', 'speaker', 'keyboard', 'mouse', 'monitor', 'tv',
            'sneakers', 'shoes', 'backpack', 'luggage', 'bag'
        ]
        
        has_product_mention = any(keyword in message_lower for keyword in product_keywords)
        
        return has_search_intent and has_product_mention


# Example usage and testing
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    assistant = ShoppingAssistant(niche="tech-gadgets")
    
    print("=== Shopping Assistant Test ===\n")
    
    # Test 1: Initial greeting
    print("User: Hi, I need help finding some wireless earbuds")
    response = assistant.chat("Hi, I need help finding some wireless earbuds")
    print(f"Assistant: {response}\n")
    
    # Test 2: Intent analysis
    print("\n=== Intent Analysis ===")
    intent = assistant.analyze_user_intent("I'm looking for wireless earbuds under $200 for working out")
    print(json.dumps(intent, indent=2))
    
    # Test 3: Product search trigger
    print("\n=== Should Search? ===")
    test_messages = [
        "I need wireless earbuds under $200",
        "What do you think about Sony?",
        "Tell me about the weather",
    ]
    
    for msg in test_messages:
        should_search = assistant.should_search_products(msg, [])
        print(f"'{msg}' -> Search: {should_search}")

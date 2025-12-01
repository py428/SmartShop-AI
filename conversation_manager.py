"""
Conversation Manager
Handles conversation state, user preferences, and session management
"""

import json
import os
from typing import List, Dict, Optional
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class ConversationManager:
    """
    Manages conversation history, user preferences, and session state
    """
    
    def __init__(self, max_history: int = 10):
        self.max_history = max_history
        self.conversation_history: List[Dict] = []
        self.user_profile: Dict = {
            'preferences': {},
            'budget': {},
            'search_history': [],
            'viewed_products': []
        }
        self.session_start = datetime.now()
        
    def add_message(self, role: str, content: str, metadata: Optional[Dict] = None):
        """
        Add a message to conversation history
        
        Args:
            role: 'user' or 'assistant'
            content: Message content
            metadata: Optional metadata (products shown, intent, etc.)
        """
        
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat(),
        }
        
        if metadata:
            message['metadata'] = metadata
        
        self.conversation_history.append(message)
        
        # Trim history if it exceeds max length
        if len(self.conversation_history) > self.max_history * 2:  # *2 for user+assistant pairs
            self.conversation_history = self.conversation_history[-self.max_history * 2:]
    
    def get_chat_history(self) -> List[Dict]:
        """
        Get conversation history in format suitable for LLM
        
        Returns:
            List of message dictionaries with role and content
        """
        
        return [
            {'role': msg['role'], 'content': msg['content']}
            for msg in self.conversation_history
        ]
    
    def update_user_preferences(self, preferences: Dict):
        """
        Update user preference profile
        
        Args:
            preferences: Dictionary of preference updates
                Example: {'brand': 'Sony', 'price_range': {'min': 100, 'max': 300}}
        """
        
        for key, value in preferences.items():
            if isinstance(value, dict) and key in self.user_profile['preferences']:
                # Merge dictionaries
                self.user_profile['preferences'][key].update(value)
            else:
                self.user_profile['preferences'][key] = value
        
        logging.info(f"Updated user preferences: {preferences}")
    
    def set_budget(self, min_price: Optional[float] = None, max_price: Optional[float] = None):
        """Set user's budget preferences"""
        
        if min_price is not None:
            self.user_profile['budget']['min'] = min_price
        if max_price is not None:
            self.user_profile['budget']['max'] = max_price
        
        logging.info(f"Budget updated: ${min_price} - ${max_price}")
    
    def get_budget(self) -> tuple:
        """Get user's budget range"""
        
        return (
            self.user_profile['budget'].get('min'),
            self.user_profile['budget'].get('max')
        )
    
    def add_search(self, query: str, results_count: int):
        """Track search queries"""
        
        search_entry = {
            'query': query,
            'timestamp': datetime.now().isoformat(),
            'results_count': results_count
        }
        
        self.user_profile['search_history'].append(search_entry)
    
    def add_viewed_product(self, product: Dict):
        """Track products user has viewed"""
        
        product_entry = {
            'title': product.get('title'),
            'price': product.get('price'),
            'asin': product.get('asin'),
            'timestamp': datetime.now().isoformat()
        }
        
        self.user_profile['viewed_products'].append(product_entry)
    
    def get_context_summary(self) -> str:
        """
        Generate a summary of the conversation context
        
        Returns:
            Human-readable context summary
        """
        
        summary_parts = []
        
        # Budget info
        budget = self.get_budget()
        if budget[0] or budget[1]:
            budget_str = f"Budget: "
            if budget[0] and budget[1]:
                budget_str += f"${budget[0]:.0f} - ${budget[1]:.0f}"
            elif budget[1]:
                budget_str += f"under ${budget[1]:.0f}"
            elif budget[0]:
                budget_str += f"over ${budget[0]:.0f}"
            summary_parts.append(budget_str)
        
        # Preferences
        if self.user_profile['preferences']:
            pref_items = []
            for key, value in self.user_profile['preferences'].items():
                if isinstance(value, (str, int, float)):
                    pref_items.append(f"{key}: {value}")
            if pref_items:
                summary_parts.append("Preferences: " + ", ".join(pref_items))
        
        # Recent searches
        if self.user_profile['search_history']:
            recent_searches = [s['query'] for s in self.user_profile['search_history'][-3:]]
            summary_parts.append("Recent searches: " + ", ".join(recent_searches))
        
        return " | ".join(summary_parts) if summary_parts else "New conversation"
    
    def export_session(self, filepath: str):
        """
        Export complete session data to JSON file
        
        Args:
            filepath: Path to save the JSON file
        """
        
        session_data = {
            'session_start': self.session_start.isoformat(),
            'session_end': datetime.now().isoformat(),
            'conversation_history': self.conversation_history,
            'user_profile': self.user_profile,
            'context_summary': self.get_context_summary()
        }
        
        try:
            with open(filepath, 'w') as f:
                json.dump(session_data, f, indent=2)
            logging.info(f"Session exported to {filepath}")
        except Exception as e:
            logging.error(f"Error exporting session: {e}")
    
    def clear_conversation(self):
        """Clear conversation history while keeping user profile"""
        
        self.conversation_history = []
        logging.info("Conversation history cleared")
    
    def reset_session(self):
        """Complete session reset"""
        
        self.conversation_history = []
        self.user_profile = {
            'preferences': {},
            'budget': {},
            'search_history': [],
            'viewed_products': []
        }
        self.session_start = datetime.now()
        logging.info("Session completely reset")
    
    def get_last_n_messages(self, n: int = 5) -> List[Dict]:
        """Get last N messages from history"""
        
        return self.conversation_history[-n:] if self.conversation_history else []
    
    def has_discussed_budget(self) -> bool:
        """Check if budget has been discussed"""
        
        budget = self.get_budget()
        return budget[0] is not None or budget[1] is not None
    
    def get_conversation_length(self) -> int:
        """Get number of exchanges in conversation"""
        
        return len([msg for msg in self.conversation_history if msg['role'] == 'user'])


class SessionStorage:
    """
    Optional: Persistent storage for conversation sessions
    Uses simple JSON file storage (can be upgraded to database)
    """
    
    def __init__(self, storage_dir: str = "sessions"):
        self.storage_dir = storage_dir
        os.makedirs(storage_dir, exist_ok=True)
    
    def save_session(self, session_id: str, manager: ConversationManager):
        """Save a conversation session"""
        
        filepath = os.path.join(self.storage_dir, f"{session_id}.json")
        manager.export_session(filepath)
    
    def load_session(self, session_id: str) -> Optional[ConversationManager]:
        """Load a previously saved session"""
        
        filepath = os.path.join(self.storage_dir, f"{session_id}.json")
        
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            manager = ConversationManager()
            manager.conversation_history = data.get('conversation_history', [])
            manager.user_profile = data.get('user_profile', {})
            manager.session_start = datetime.fromisoformat(data.get('session_start'))
            
            logging.info(f"Session {session_id} loaded successfully")
            return manager
            
        except FileNotFoundError:
            logging.warning(f"Session {session_id} not found")
            return None
        except Exception as e:
            logging.error(f"Error loading session: {e}")
            return None
    
    def list_sessions(self) -> List[str]:
        """List all saved session IDs"""
        
        try:
            files = os.listdir(self.storage_dir)
            return [f.replace('.json', '') for f in files if f.endswith('.json')]
        except Exception as e:
            logging.error(f"Error listing sessions: {e}")
            return []


# Example usage and testing
if __name__ == "__main__":
    print("=== Conversation Manager Test ===\n")
    
    manager = ConversationManager(max_history=10)
    
    # Simulate a conversation
    manager.add_message('user', 'I need wireless earbuds')
    manager.add_message('assistant', 'I can help with that! What\'s your budget?')
    manager.add_message('user', 'Under $200')
    
    # Update preferences
    manager.set_budget(max_price=200)
    manager.update_user_preferences({'use_case': 'workout', 'brand_preference': 'Sony or Apple'})
    
    # Add search
    manager.add_search('wireless earbuds under $200', 5)
    
    # Print context
    print("Context Summary:")
    print(manager.get_context_summary())
    print("\nConversation History:")
    for msg in manager.get_chat_history():
        print(f"{msg['role'].upper()}: {msg['content']}")
    
    print(f"\nConversation Length: {manager.get_conversation_length()} exchanges")
    print(f"Budget Discussed: {manager.has_discussed_budget()}")
    
    # Test session export
    print("\n=== Testing Session Export ===")
    manager.export_session('test_session.json')
    print("Session exported to test_session.json")

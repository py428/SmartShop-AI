"""
Product Recommendation Engine
Handles product search, API integration, and affiliate link generation
"""

import os
import json
import requests
from typing import List, Dict, Optional
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class ProductEngine:
    """
    Core recommendation engine that queries product APIs and formats affiliate links
    """
    
    def __init__(self):
        self.rapidapi_key = os.getenv('RAPIDAPI_KEY', '')
        self.amazon_tag = os.getenv('AMAZON_AFFILIATE_TAG', 'smartshop-20')
        self.bestbuy_key = os.getenv('BESTBUY_API_KEY', '')
        self.niche = os.getenv('PRODUCT_NICHE', 'tech-gadgets')
        
    def search_products_amazon(self, query: str, max_results: int = 5, 
                              min_price: Optional[float] = None, 
                              max_price: Optional[float] = None) -> List[Dict]:
        """
        Search for products using Amazon Product API via RapidAPI
        
        Args:
            query: Search query (e.g., "wireless earbuds under $100")
            max_results: Maximum number of products to return
            min_price: Minimum price filter
            max_price: Maximum price filter
            
        Returns:
            List of product dictionaries with formatted data
        """
        
        # For demonstration, using mock data structure
        # In production, replace with actual API calls
        
        if not self.rapidapi_key or self.rapidapi_key == 'your_rapidapi_key_here':
            logging.warning("RapidAPI key not configured. Using mock data.")
            return self._get_mock_products(query, max_results, min_price, max_price)
        
        try:
            # Example RapidAPI Amazon Product Search endpoint
            url = "https://real-time-amazon-data.p.rapidapi.com/search"
            
            headers = {
                "X-RapidAPI-Key": self.rapidapi_key,
                "X-RapidAPI-Host": "real-time-amazon-data.p.rapidapi.com"
            }
            
            params = {
                "query": query,
                "page": "1",
                "country": "US",
                "category_id": self._get_category_for_niche()
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                products = self._parse_amazon_response(data, max_results, min_price, max_price)
                return products
            else:
                logging.error(f"API Error: {response.status_code}")
                return self._get_mock_products(query, max_results, min_price, max_price)
                
        except Exception as e:
            logging.error(f"Error searching products: {e}")
            return self._get_mock_products(query, max_results, min_price, max_price)
    
    def _get_category_for_niche(self) -> str:
        """Map niche to Amazon category ID"""
        categories = {
            'tech-gadgets': 'aps',
            'electronics': 'electronics',
            'sneakers': 'fashion-sneakers',
            'travel': 'sporting-goods',
            'fashion': 'fashion'
        }
        return categories.get(self.niche, 'aps')
    
    def _parse_amazon_response(self, data: Dict, max_results: int, 
                               min_price: Optional[float], 
                               max_price: Optional[float]) -> List[Dict]:
        """Parse Amazon API response into standardized format"""
        products = []
        
        items = data.get('data', {}).get('products', [])[:max_results]
        
        for item in items:
            try:
                price = float(item.get('product_price', '0').replace('$', '').replace(',', ''))
                
                # Apply price filters
                if min_price and price < min_price:
                    continue
                if max_price and price > max_price:
                    continue
                
                product = {
                    'title': item.get('product_title', 'N/A'),
                    'price': price,
                    'currency': 'USD',
                    'rating': float(item.get('product_star_rating', '0')),
                    'reviews': int(item.get('product_num_ratings', '0')),
                    'image_url': item.get('product_photo', ''),
                    'product_url': item.get('product_url', ''),
                    'asin': item.get('asin', ''),
                    'affiliate_link': self._generate_affiliate_link(item.get('asin', '')),
                    'features': item.get('product_details', ''),
                    'availability': item.get('product_availability', 'In Stock'),
                    'source': 'Amazon'
                }
                products.append(product)
                
            except (ValueError, TypeError) as e:
                logging.warning(f"Error parsing product: {e}")
                continue
        
        return products
    
    def _generate_affiliate_link(self, asin: str) -> str:
        """Generate Amazon affiliate link with tracking tag"""
        if not asin:
            return ""
        
        base_url = "https://www.amazon.com/dp/"
        return f"{base_url}{asin}?tag={self.amazon_tag}"
    
    def _get_mock_products(self, query: str, max_results: int = 5,
                          min_price: Optional[float] = None,
                          max_price: Optional[float] = None) -> List[Dict]:
        """
        Return mock product data for testing/demonstration
        This simulates real API responses
        """
        
        mock_database = {
            'wireless earbuds': [
                {
                    'title': 'Sony WF-1000XM5 Wireless Earbuds',
                    'price': 299.99,
                    'currency': 'USD',
                    'rating': 4.7,
                    'reviews': 2847,
                    'image_url': 'https://m.media-amazon.com/images/I/51H5qLermtL._AC_SL1500_.jpg',
                    'asin': 'B0C33XXS56',
                    'features': 'Industry-leading noise cancellation, 8-hour battery life, premium sound quality',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                },
                {
                    'title': 'Apple AirPods Pro (2nd Generation)',
                    'price': 249.99,
                    'currency': 'USD',
                    'rating': 4.8,
                    'reviews': 5632,
                    'image_url': 'https://m.media-amazon.com/images/I/61SUj2aKoEL._AC_SL1500_.jpg',
                    'asin': 'B0CHWRXH8B',
                    'features': 'Active noise cancellation, adaptive transparency, spatial audio',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                },
                {
                    'title': 'Samsung Galaxy Buds2 Pro',
                    'price': 179.99,
                    'currency': 'USD',
                    'rating': 4.5,
                    'reviews': 1928,
                    'image_url': 'https://m.media-amazon.com/images/I/51S8iJw3SQL._AC_SL1500_.jpg',
                    'asin': 'B0B2SH4CN8',
                    'features': 'Intelligent ANC, 360 audio, IPX7 water resistance',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                }
            ],
            'laptop': [
                {
                    'title': 'Apple MacBook Air M2 13-inch',
                    'price': 1099.00,
                    'currency': 'USD',
                    'rating': 4.8,
                    'reviews': 3241,
                    'image_url': 'https://m.media-amazon.com/images/I/71f5Eu5lJSL._AC_SL1500_.jpg',
                    'asin': 'B0B3C2R8MP',
                    'features': 'M2 chip, 8GB RAM, 256GB SSD, Liquid Retina display',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                },
                {
                    'title': 'Dell XPS 13 Plus',
                    'price': 1299.99,
                    'currency': 'USD',
                    'rating': 4.6,
                    'reviews': 892,
                    'image_url': 'https://m.media-amazon.com/images/I/71S8qCfDq5L._AC_SL1500_.jpg',
                    'asin': 'B09V8F3ZYK',
                    'features': '12th Gen Intel i7, 16GB RAM, 512GB SSD, 13.4" FHD+',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                }
            ],
            'smartwatch': [
                {
                    'title': 'Apple Watch Series 9 GPS',
                    'price': 399.00,
                    'currency': 'USD',
                    'rating': 4.9,
                    'reviews': 4521,
                    'image_url': 'https://m.media-amazon.com/images/I/71v2jVh6nIL._AC_SL1500_.jpg',
                    'asin': 'B0CHX9CY7W',
                    'features': 'S9 chip, always-on Retina display, health monitoring',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                },
                {
                    'title': 'Samsung Galaxy Watch 6',
                    'price': 299.99,
                    'currency': 'USD',
                    'rating': 4.6,
                    'reviews': 2184,
                    'image_url': 'https://m.media-amazon.com/images/I/71h5sP5GdkL._AC_SL1500_.jpg',
                    'asin': 'B0C79GXHMS',
                    'features': 'Advanced sleep tracking, fitness monitoring, Wear OS',
                    'availability': 'In Stock',
                    'source': 'Amazon'
                }
            ]
        }
        
        # Find matching products based on query keywords
        products = []
        query_lower = query.lower()
        
        for category, items in mock_database.items():
            if category in query_lower or any(word in query_lower for word in category.split()):
                products.extend(items)
        
        # If no specific match, return tech gadget samples
        if not products:
            products = mock_database.get('wireless earbuds', [])
        
        # Apply price filters
        if min_price:
            products = [p for p in products if p['price'] >= min_price]
        if max_price:
            products = [p for p in products if p['price'] <= max_price]
        
        # Generate affiliate links
        for product in products:
            product['product_url'] = f"https://www.amazon.com/dp/{product['asin']}"
            product['affiliate_link'] = self._generate_affiliate_link(product['asin'])
        
        return products[:max_results]
    
    def format_product_card(self, product: Dict) -> str:
        """
        Format product data into a beautiful text card for chat display
        
        Returns:
            Formatted product card as HTML/Markdown string
        """
        
        stars = "⭐" * int(product.get('rating', 0))
        
        card = f"""
### 🛍️ {product.get('title', 'Product')}

**Price:** ${product.get('price', 0):.2f} {product.get('currency', 'USD')}  
**Rating:** {stars} {product.get('rating', 0)}/5 ({product.get('reviews', 0):,} reviews)  
**Availability:** {product.get('availability', 'Check availability')}

**Key Features:**  
{product.get('features', 'No features available')}

🔗 [**Buy Now - Click Here**]({product.get('affiliate_link', '#')})
        """
        
        return card.strip()
    
    def format_product_comparison(self, products: List[Dict]) -> str:
        """
        Format multiple products into a comparison table
        """
        
        if not products:
            return "No products found matching your criteria."
        
        comparison = "## 🎯 Product Recommendations\n\n"
        comparison += "Here are the best options I found for you:\n\n"
        
        for idx, product in enumerate(products, 1):
            comparison += f"**Option {idx}:**\n"
            comparison += self.format_product_card(product)
            comparison += "\n\n---\n\n"
        
        return comparison
    
    def extract_price_from_query(self, query: str) -> tuple:
        """
        Extract price range from user query
        
        Returns:
            (min_price, max_price) tuple
        """
        import re
        
        # Look for patterns like "under $500", "$200-$400", "between $100 and $300"
        min_price = None
        max_price = None
        
        # Pattern: "under $X" or "below $X"
        under_match = re.search(r'(?:under|below|less than)\s*\$?(\d+(?:,\d{3})*(?:\.\d{2})?)', query, re.I)
        if under_match:
            max_price = float(under_match.group(1).replace(',', ''))
        
        # Pattern: "$X-$Y" or "$X to $Y"
        range_match = re.search(r'\$?(\d+(?:,\d{3})*(?:\.\d{2})?)\s*(?:-|to)\s*\$?(\d+(?:,\d{3})*(?:\.\d{2})?)', query, re.I)
        if range_match:
            min_price = float(range_match.group(1).replace(',', ''))
            max_price = float(range_match.group(2).replace(',', ''))
        
        # Pattern: "over $X" or "above $X"
        over_match = re.search(r'(?:over|above|more than)\s*\$?(\d+(?:,\d{3})*(?:\.\d{2})?)', query, re.I)
        if over_match:
            min_price = float(over_match.group(1).replace(',', ''))
        
        return min_price, max_price


# Example usage and testing
if __name__ == "__main__":
    engine = ProductEngine()
    
    # Test product search
    print("Testing Product Search Engine...\n")
    
    query = "wireless earbuds under $200"
    print(f"Query: {query}")
    
    min_price, max_price = engine.extract_price_from_query(query)
    print(f"Extracted price range: ${min_price} - ${max_price}\n")
    
    products = engine.search_products_amazon(query, max_results=3, min_price=min_price, max_price=max_price)
    
    print(engine.format_product_comparison(products))

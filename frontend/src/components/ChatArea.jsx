import React, { useRef, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import MessageBubble from './MessageBubble'
import ProductCard from './ProductCard'
import { Loader2 } from 'lucide-react'

const ChatArea = ({ messages, isLoading }) => {
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages, isLoading])

  return (
    <div className="flex-1 overflow-y-auto px-4 pb-4 custom-scrollbar">
      <div className="max-w-4xl mx-auto space-y-4">
        <AnimatePresence mode="popLayout">
          {messages.length === 0 && !isLoading && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              className="text-center py-20"
            >
              <div className="glass p-8 rounded-2xl inline-block">
                <h2 className="text-2xl font-bold text-white mb-4">
                  👋 Welcome to SmartShop AI!
                </h2>
                <p className="text-gray-300 mb-6 max-w-md">
                  I'm your personal shopping assistant. Tell me what you're looking for, 
                  and I'll help you find the perfect products!
                </p>
                <div className="space-y-2 text-left">
                  <p className="text-sm text-gray-400">Try asking:</p>
                  <div className="space-y-2">
                    {[
                      "I need wireless earbuds under $150",
                      "Best laptop for programming around $1000",
                      "Show me smartwatches with good battery life"
                    ].map((example, i) => (
                      <div key={i} className="glass-hover p-3 rounded-lg text-sm text-gray-300">
                        "{example}"
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </motion.div>
          )}

          {messages.map((message, index) => (
            <motion.div
              key={message.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ delay: index * 0.1 }}
            >
              <MessageBubble message={message} />
              
              {/* Render product cards if present */}
              {message.products && message.products.length > 0 && (
                <motion.div
                  initial={{ opacity: 0, scale: 0.95 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ delay: 0.2 }}
                  className="mt-4 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4"
                >
                  {message.products.map((product, idx) => (
                    <ProductCard key={idx} product={product} />
                  ))}
                </motion.div>
              )}
            </motion.div>
          ))}

          {isLoading && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="flex items-center gap-3 glass p-4 rounded-2xl w-fit"
            >
              <Loader2 className="w-5 h-5 animate-spin text-deep-violet-400" />
              <span className="text-gray-300">Thinking...</span>
            </motion.div>
          )}
        </AnimatePresence>
        <div ref={messagesEndRef} />
      </div>
    </div>
  )
}

export default ChatArea

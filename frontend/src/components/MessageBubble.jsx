import React from 'react'
import { motion } from 'framer-motion'
import { User, Bot } from 'lucide-react'

const MessageBubble = ({ message }) => {
  const isUser = message.type === 'user'

  return (
    <div className={`flex gap-3 ${isUser ? 'flex-row-reverse' : 'flex-row'}`}>
      {/* Avatar */}
      <motion.div
        initial={{ scale: 0 }}
        animate={{ scale: 1 }}
        className={`
          w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0
          ${isUser 
            ? 'bg-gradient-to-br from-deep-violet-500 to-deep-violet-700' 
            : 'glass neon-glow-blue'
          }
        `}
      >
        {isUser ? (
          <User className="w-5 h-5 text-white" />
        ) : (
          <Bot className="w-5 h-5 text-blue-300" />
        )}
      </motion.div>

      {/* Message content */}
      <motion.div
        initial={{ opacity: 0, x: isUser ? 20 : -20 }}
        animate={{ opacity: 1, x: 0 }}
        className={`
          max-w-2xl rounded-2xl p-4
          ${isUser 
            ? 'bg-gradient-to-r from-deep-violet-600 to-deep-violet-700 text-white' 
            : 'glass text-white'
          }
        `}
      >
        <p className="text-sm leading-relaxed whitespace-pre-wrap">{message.content}</p>
        <p className="text-xs mt-2 opacity-60">
          {new Date(message.timestamp).toLocaleTimeString([], { 
            hour: '2-digit', 
            minute: '2-digit' 
          })}
        </p>
      </motion.div>
    </div>
  )
}

export default MessageBubble

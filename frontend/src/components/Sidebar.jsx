import React from 'react'
import { motion } from 'framer-motion'
import { History, Trash2, ChevronDown } from 'lucide-react'

const Sidebar = ({ chatHistory, currentNiche, onNicheChange, onClearSession, onSelectHistory }) => {
  const niches = [
    { value: 'tech', label: '💻 Tech & Gadgets', emoji: '💻' },
    { value: 'fashion', label: '👗 Fashion', emoji: '👗' },
    { value: 'home', label: '🏠 Home & Living', emoji: '🏠' },
    { value: 'sports', label: '⚽ Sports & Fitness', emoji: '⚽' },
    { value: 'beauty', label: '💄 Beauty & Care', emoji: '💄' },
  ]

  return (
    <motion.aside
      initial={{ opacity: 0, x: -50 }}
      animate={{ opacity: 1, x: 0 }}
      className="w-80 glass m-4 rounded-2xl p-6 flex flex-col"
    >
      {/* Niche Selector */}
      <div className="mb-6">
        <h3 className="text-sm font-semibold text-gray-400 mb-3 uppercase tracking-wide">
          Shopping Category
        </h3>
        <div className="relative">
          <select
            value={currentNiche}
            onChange={(e) => onNicheChange(e.target.value)}
            className="w-full glass-hover px-4 py-3 rounded-xl appearance-none cursor-pointer
                     text-white font-medium focus:outline-none focus:ring-2 
                     focus:ring-deep-violet-500 transition-all"
          >
            {niches.map((niche) => (
              <option key={niche.value} value={niche.value} className="bg-obsidian-900">
                {niche.label}
              </option>
            ))}
          </select>
          <ChevronDown className="absolute right-4 top-1/2 -translate-y-1/2 w-5 h-5 
                                text-gray-400 pointer-events-none" />
        </div>
      </div>

      {/* Chat History */}
      <div className="flex-1 overflow-hidden flex flex-col">
        <div className="flex items-center justify-between mb-3">
          <h3 className="text-sm font-semibold text-gray-400 uppercase tracking-wide flex items-center gap-2">
            <History className="w-4 h-4" />
            Chat History
          </h3>
        </div>
        
        <div className="flex-1 overflow-y-auto space-y-2 custom-scrollbar">
          {chatHistory.length === 0 ? (
            <div className="text-gray-500 text-sm italic text-center py-8">
              No previous chats
            </div>
          ) : (
            chatHistory.map((chat) => (
              <motion.button
                key={chat.id}
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                onClick={() => onSelectHistory(chat.id)}
                className="w-full glass-hover p-3 rounded-lg text-left transition-all"
              >
                <p className="text-sm font-medium text-white truncate">{chat.title}</p>
                <p className="text-xs text-gray-400 mt-1">{chat.date}</p>
              </motion.button>
            ))
          )}
        </div>
      </div>

      {/* Clear Session Button */}
      <motion.button
        whileHover={{ scale: 1.02 }}
        whileTap={{ scale: 0.98 }}
        onClick={onClearSession}
        className="mt-6 w-full glass-hover px-4 py-3 rounded-xl text-white font-medium
                 flex items-center justify-center gap-2 hover:bg-red-500/20 
                 transition-all border border-red-500/30"
      >
        <Trash2 className="w-4 h-4" />
        Clear Session
      </motion.button>

      {/* Branding */}
      <div className="mt-6 pt-6 border-t border-white/10">
        <p className="text-xs text-gray-500 text-center">
          Powered by AI • Secure & Private
        </p>
      </div>
    </motion.aside>
  )
}

export default Sidebar

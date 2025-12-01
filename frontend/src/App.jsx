import React, { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import Sidebar from './components/Sidebar'
import ChatArea from './components/ChatArea'
import InputBar from './components/InputBar'
import { chatService } from './services/chatService'

function App() {
  const [messages, setMessages] = useState([])
  const [chatHistory, setChatHistory] = useState([])
  const [currentNiche, setCurrentNiche] = useState('tech')
  const [isLoading, setIsLoading] = useState(false)

  // Load chat history on mount
  useEffect(() => {
    const history = chatService.getChatHistory()
    setChatHistory(history)
  }, [])

  const handleSendMessage = async (message) => {
    // Add user message immediately
    const userMessage = {
      id: Date.now(),
      type: 'user',
      content: message,
      timestamp: new Date().toISOString()
    }
    
    setMessages(prev => [...prev, userMessage])
    setIsLoading(true)

    try {
      // Send to backend
      const response = await chatService.sendMessage(message, currentNiche)
      
      // Add AI response
      const aiMessage = {
        id: Date.now() + 1,
        type: 'assistant',
        content: response.message,
        products: response.products || [],
        timestamp: new Date().toISOString()
      }
      
      setMessages(prev => [...prev, aiMessage])
    } catch (error) {
      console.error('Error sending message:', error)
      const errorMessage = {
        id: Date.now() + 1,
        type: 'assistant',
        content: "I'm having trouble connecting right now. Please try again in a moment.",
        timestamp: new Date().toISOString()
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
    }
  }

  const handleVoiceInput = async (audioBlob) => {
    setIsLoading(true)
    try {
      const transcript = await chatService.sendVoiceMessage(audioBlob)
      if (transcript) {
        await handleSendMessage(transcript)
      }
    } catch (error) {
      console.error('Error processing voice:', error)
    } finally {
      setIsLoading(false)
    }
  }

  const handleClearSession = () => {
    setMessages([])
    chatService.clearHistory()
    setChatHistory([])
  }

  const handleSelectHistory = (historyId) => {
    // Load specific chat history
    console.log('Loading history:', historyId)
  }

  return (
    <div className="relative min-h-screen bg-deep-violet-gradient overflow-hidden">
      {/* Animated smoke/fog effect */}
      <div className="smoke-effect" />
      
      {/* Main layout */}
      <div className="relative z-10 flex h-screen">
        {/* Sidebar */}
        <Sidebar
          chatHistory={chatHistory}
          currentNiche={currentNiche}
          onNicheChange={setCurrentNiche}
          onClearSession={handleClearSession}
          onSelectHistory={handleSelectHistory}
        />
        
        {/* Main chat area */}
        <div className="flex-1 flex flex-col">
          {/* Header */}
          <motion.header
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="glass p-6 m-4 rounded-2xl"
          >
            <h1 className="text-4xl font-bold neon-purple mb-2">
              🛍️ SmartShop AI
            </h1>
            <p className="text-gray-300 text-lg">
              Your Intelligent Shopping Assistant
            </p>
          </motion.header>

          {/* Chat messages */}
          <ChatArea messages={messages} isLoading={isLoading} />

          {/* Input bar */}
          <InputBar
            onSendMessage={handleSendMessage}
            onVoiceInput={handleVoiceInput}
            isLoading={isLoading}
          />
        </div>
      </div>
    </div>
  )
}

export default App

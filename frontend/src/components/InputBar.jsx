import React, { useState, useRef } from 'react'
import { motion } from 'framer-motion'
import { Send, Mic, MicOff } from 'lucide-react'

const InputBar = ({ onSendMessage, onVoiceInput, isLoading }) => {
  const [message, setMessage] = useState('')
  const [isRecording, setIsRecording] = useState(false)
  const mediaRecorderRef = useRef(null)
  const audioChunksRef = useRef([])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (message.trim() && !isLoading) {
      onSendMessage(message)
      setMessage('')
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit(e)
    }
  }

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const mediaRecorder = new MediaRecorder(stream)
      mediaRecorderRef.current = mediaRecorder
      audioChunksRef.current = []

      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data)
      }

      mediaRecorder.onstop = () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' })
        onVoiceInput(audioBlob)
        stream.getTracks().forEach(track => track.stop())
      }

      mediaRecorder.start()
      setIsRecording(true)
    } catch (error) {
      console.error('Error accessing microphone:', error)
      alert('Could not access microphone. Please check permissions.')
    }
  }

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop()
      setIsRecording(false)
    }
  }

  return (
    <div className="p-4">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-4xl mx-auto"
      >
        <form onSubmit={handleSubmit} className="glass rounded-2xl p-4 flex items-end gap-3">
          {/* Text Input */}
          <div className="flex-1">
            <textarea
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask me anything about products... (e.g., 'I need wireless earbuds under $200')"
              rows={1}
              disabled={isLoading}
              className="w-full bg-transparent text-white placeholder-gray-500 
                       focus:outline-none resize-none max-h-32"
              style={{ 
                minHeight: '24px',
                maxHeight: '128px' 
              }}
              onInput={(e) => {
                e.target.style.height = 'auto'
                e.target.style.height = e.target.scrollHeight + 'px'
              }}
            />
          </div>

          {/* Voice Button */}
          <motion.button
            type="button"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={isRecording ? stopRecording : startRecording}
            disabled={isLoading}
            className={`
              p-3 rounded-xl transition-all flex-shrink-0
              ${isRecording 
                ? 'bg-red-500 neon-glow-purple animate-pulse' 
                : 'glass-hover hover:neon-glow-blue'
              }
              ${isLoading ? 'opacity-50 cursor-not-allowed' : ''}
            `}
          >
            {isRecording ? (
              <MicOff className="w-5 h-5 text-white" />
            ) : (
              <Mic className="w-5 h-5 text-white" />
            )}
          </motion.button>

          {/* Send Button */}
          <motion.button
            type="submit"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            disabled={!message.trim() || isLoading}
            className={`
              p-3 rounded-xl transition-all flex-shrink-0
              bg-gradient-to-r from-deep-violet-600 to-blue-600
              ${!message.trim() || isLoading 
                ? 'opacity-50 cursor-not-allowed' 
                : 'neon-glow-purple hover:neon-glow-blue'
              }
            `}
          >
            <Send className="w-5 h-5 text-white" />
          </motion.button>
        </form>

        {/* Hint text */}
        <p className="text-xs text-gray-500 text-center mt-2">
          Press Enter to send • Shift+Enter for new line • Click mic for voice input
        </p>
      </motion.div>
    </div>
  )
}

export default InputBar

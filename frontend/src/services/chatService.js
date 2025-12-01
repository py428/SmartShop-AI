import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api'

class ChatService {
  constructor() {
    this.api = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    })
  }

  async sendMessage(message, niche = 'tech') {
    try {
      const response = await this.api.post('/chat', {
        message,
        niche,
      })
      return response.data
    } catch (error) {
      console.error('Error sending message:', error)
      throw error
    }
  }

  async sendVoiceMessage(audioBlob) {
    try {
      const formData = new FormData()
      formData.append('audio', audioBlob, 'recording.webm')

      const response = await this.api.post('/voice', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      return response.data.transcript
    } catch (error) {
      console.error('Error sending voice message:', error)
      throw error
    }
  }

  getChatHistory() {
    const history = localStorage.getItem('chatHistory')
    return history ? JSON.parse(history) : []
  }

  saveChatHistory(history) {
    localStorage.setItem('chatHistory', JSON.stringify(history))
  }

  clearHistory() {
    localStorage.removeItem('chatHistory')
  }
}

export const chatService = new ChatService()

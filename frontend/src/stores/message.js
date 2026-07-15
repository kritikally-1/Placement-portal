import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export const useMessageStore = defineStore('messageStore', () => {
  const errorMessage = ref('')
  
  function updateErrorMessage(message) {
    errorMessage.value = message
    setTimeout(() => {
      errorMessage.value = ''      
    }, 3000);
  }

  return { errorMessage, updateErrorMessage }
})

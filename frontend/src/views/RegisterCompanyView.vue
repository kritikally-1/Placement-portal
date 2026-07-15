<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useCompanyStore } from '@/stores/company'
import { useMessageStore } from '@/stores/message'

const router = useRouter()
const company_store = useCompanyStore()
const message_store = useMessageStore()

const name = ref('')
const location = ref('')
const industry = ref('')
const description = ref('')

async function registerCompany() {

  if (!name.value || !location.value || !industry.value) {
    message_store.updateErrorMessage("Please fill all required fields")
    return
  }

  try {

    await company_store.createCompany({
      name: name.value,
      location: location.value,
      industry: industry.value,
      description: description.value
    })

    message_store.updateErrorMessage("Company created. Waiting for admin approval.")
    router.push('/')

  } catch (err) {
    message_store.updateErrorMessage(err.message)
  }
}
</script>

<template>
<div class="container mt-4">
  <h2>Register Company</h2>

  <form @submit.prevent="registerCompany">

    <div class="mb-3">
      <label>Company Name</label>
      <input class="form-control" v-model="name">
    </div>

    <div class="mb-3">
      <label>Location</label>
      <input class="form-control" v-model="location">
    </div>

    <div class="mb-3">
      <label>Industry</label>
      <input class="form-control" v-model="industry">
    </div>

    <div class="mb-3">
      <label>Description</label>
      <textarea class="form-control" v-model="description"></textarea>
    </div>

    <button class="btn btn-primary">Submit</button>

  </form>
</div>
</template>
<script setup>
import { useRoute, useRouter } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useCompanyStore } from '@/stores/company'
import { useCredentialStore } from '@/stores/auth';

const route = useRoute()
const router = useRouter()
const credential_store = useCredentialStore();
const company_store = useCompanyStore();

const company = ref()
const userRole = computed(() => credential_store.getUserRole());



onMounted(async () => {
  company.value = await company_store.getCompanyById(route.params.id)
})

async function approveCompany() {
  await company_store.updateCompany(company.value.company_id, {
    approval_status_id: 2
  })

  company.value = await company_store.getCompanyById(route.params.id)
  router.push('/')
}

async function toggleCompanyStatus() {

  const newStatus = company.value.active_status ? false : true

  await company_store.updateCompany(company.value.company_id, {
    active_status: newStatus
  })

  company.value = await company_store.getCompanyById(route.params.id)
}  
async function rejectCompany() {
  await company_store.updateCompany(company.value.company_id, {
    approval_status_id: 3
  })

  company.value = await company_store.getCompanyById(route.params.id)
  router.push('/')
}

async function deleteCompany() {
  if (!confirm("Are you sure you want to delete this company?")) return

  await company_store.deleteCompany(company.value.company_id)

  router.push('/')
}
</script>

<template>
  <div v-if="company" class="container center-fluid">
    <div >
    <h3>Company Details</h3>

    <p><strong>Name:</strong> {{ company.name }}</p>
    <p><strong>Description:</strong> {{ company.description }}</p>
    <p><strong>Location</strong> {{ company.location }}</p>
    <p><strong>Industry</strong> {{ company.industry }}</p>
    <p><strong>Status:</strong> {{ company.approval_status }}</p>
    <p><strong>Blacklist:</strong> {{ company.active_status ? "No" : "Yes" }}</p>
    </div>
    <div v-if="userRole === 'admin'">
      <button
        v-if="company?.approval_status === 'Pending'"
        class="btn btn-success btn-sm me-2"
        @click="approveCompany"
      >
        Approve
      </button>

      <button v-if="company?.approval_status === 'Pending'"  class="btn btn-warning btn-sm me-2"  @click="rejectCompany">
        Reject
      </button>

    <button
      v-if="company?.active_status"
      class="btn btn-danger btn-sm"
      @click="toggleCompanyStatus"
    >
      Blacklist Company
    </button>

    <button
      v-if="!company?.active_status"
      class="btn btn-success btn-sm"
      @click="toggleCompanyStatus"
    >
      Remove Blacklist
    </button>

    <button
      v-if="userRole === 'admin'"
      class="btn btn-danger btn-sm ms-2"
      @click="deleteCompany"
    >
      Delete Company
    </button>
    </div>

    <RouterLink :to="`/`" class="btn btn-primary btn-sm">Dashboard</RouterLink>
  </div>
</template>
<script setup>
import { RouterLink, useRoute} from 'vue-router'
import { useCredentialStore } from '@/stores/auth';
import { useApplicationStore } from '@/stores/application';
import { onMounted, ref, computed } from 'vue';

const credential_store = useCredentialStore();
const application_store = useApplicationStore();
const applications = ref([]);

const userRole = computed(() => credential_store.getUserRole());
const isHistoryPage = computed(() => route.path === '/applications/history')
const route = useRoute();

async function exportCSV(){

  await fetch("http://127.0.0.1:5000/api/export/applications", {
    method: "GET",
    headers: {
      "Authentication-Token": credential_store.getAuthToken()
    }
  })

  alert("CSV export started. You will receive an email when ready.")
}

onMounted(async () => {
    if (userRole.value === 'admin' || userRole.value === 'student') {
        try {
            applications.value = await application_store.getApplications();
        } catch (errorMessage) {
            console.error(errorMessage);            
        }
    }
});
</script>

<template>  
  <div v-if="userRole === 'company' || userRole === 'admin'">
    <div class="container-fluid">
      <table class="table table-striped">
        <thead>
          <tr>
            <th>Name</th>
            <th>Description</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="application in applications" :key="application.id">
            <td>{{ application.student.name }}</td>
            <td>{{ application.placement_drive.job_title }}</td>
            <td>
                <RouterLink  :to="`/applications/${application.id}`"  class="btn btn-primary btn-sm">
                View
                </RouterLink>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <div v-else-if="userRole === 'student'">

    <div class="container-fluid">

      <button class="btn btn-success mb-3" @click="exportCSV">
        Export Applications CSV
      </button>

      <table class="table table-striped">
        <thead>
          <tr>
            <th> S. No. </th>
            <th>Job Title</th>
            <th>Company</th>
            <th>Applied On</th>
            <th>Status</th>
            <th v-if="!isHistoryPage" >Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(application, index) in applications" :key="application.id">
            <td>{{ index + 1 }}</td>
            <td>{{ application.placement_drive.job_title }}</td>
            <td>{{ application.placement_drive.company_name }}</td>
            <td>{{ application.application_date }}</td>
            <td>{{ application.approval_status }}</td>
            <td v-if="!isHistoryPage">
              <RouterLink :to="`/applications/${application.id}`" class="btn btn-primary btn-sm">
                View
              </RouterLink>
            </td>
          </tr>
        </tbody>
      </table>

    </div>

  </div>
</template>
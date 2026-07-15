<script setup>
import { RouterLink} from 'vue-router'
import { useCredentialStore } from '@/stores/auth';
import { useCompanyStore } from '@/stores/company';
import { onMounted, ref, computed, defineProps } from 'vue';

const props = defineProps(['searchQuery']);

const credential_store = useCredentialStore();
const company_store = useCompanyStore();
const companies = ref([]);

const pendingCompanies = computed(() =>
  companies.value.filter(company =>
    company.approval_status === 'Pending' &&
    (company.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
     company.industry.toLowerCase().includes(props.searchQuery.toLowerCase()))
  )
)

const approvedCompanies = computed(() =>
  companies.value.filter(company =>
    company.approval_status === 'Approved' &&
    (company.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
     company.industry.toLowerCase().includes(props.searchQuery.toLowerCase()))
  )
)

const rejectedCompanies = computed(() =>
  companies.value.filter(company =>
    company.approval_status === 'Rejected' &&
    (company.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
     company.industry.toLowerCase().includes(props.searchQuery.toLowerCase()))
  )
)


onMounted(async () => {
    if (credential_store.getUserRole() === 'admin') {
        try {
            companies.value = await company_store.getCompanies();
        } catch (errorMessage) {
            console.error(errorMessage);            
        }
    }
     
});




</script>

<template>
<div>
  <div class="container-fluid">

    <h4>Pending Companies</h4>
    <table class="table table-striped">
      <thead>
        <tr>
          <th>Name</th>
          <th>Description</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="company in pendingCompanies" :key="company.company_id">
          <td>{{ company.name }}</td>
          <td>{{ company.description }}</td>
          <td>
            <RouterLink :to="`/companies/${company.company_id}`" class="btn btn-primary btn-sm">Edit</RouterLink>
          </td>
        </tr>
      </tbody>
    </table>

    <h4>Approved Companies</h4>
    <table class="table table-striped">
      <thead>
        <tr>
          <th>Name</th>
          <th>Description</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="company in approvedCompanies" :key="company.company_id">
          <td>{{ company.name }}</td>
          <td>{{ company.description }}</td>
          <td>
            <RouterLink :to="`/companies/${company.company_id}`" class="btn btn-primary btn-sm">Edit</RouterLink>
          </td>
        </tr>
      </tbody>
    </table>

    <h4>Rejected Companies</h4>
    <table class="table table-striped">
      <thead>
        <tr>
          <th>Name</th>
          <th>Description</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="company in rejectedCompanies" :key="company.company_id">
          <td>{{ company.name }}</td>
          <td>{{ company.description }}</td>
          <td>
            <RouterLink :to="`/companies/${company.company_id}`" class="btn btn-primary btn-sm">Edit</RouterLink>
          </td>
        </tr>
      </tbody>
    </table>

  </div>
</div>

</template>
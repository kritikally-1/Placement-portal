<script setup>
import PlacementDrives from '@/components/PlacementDrives.vue';
import Companies from '@/components/Companies.vue';
import Students from '@/components/Students.vue';
import Applications from '@/components/Applications.vue';

import { RouterLink} from 'vue-router'
import { computed, ref , onMounted, defineProps} from 'vue';
import { useCredentialStore } from '@/stores/auth';
import { useStatsStore } from '@/stores/stats';
import { useCompanyStore } from '@/stores/company'
import { useStudentStore } from '@/stores/student'
import { useRouter } from 'vue-router'

const props = defineProps(['searchQuery'])

const credential_store = useCredentialStore();
const company_store = useCompanyStore()
const student_store = useStudentStore() 
const router = useRouter()
const userRole = computed(() => credential_store.getUserRole());

const stats_store = useStatsStore();
const waitingApproval = ref(false)

const stats = ref({})
onMounted(async () => {
    if (credential_store.getUserRole() === 'admin') {
        stats.value = await stats_store.getAdminStats()
    }

    if (credential_store.getUserRole() === 'company') {

        const result = await company_store.getMyCompany()

        if (!result.exists) {
            router.push('/company/register')
            return
        }

        if (result.company.approval_status !== "Approved") {
            waitingApproval.value = true
            return
        }
    }

    if (credential_store.getUserRole() === 'student') {

    const result = await student_store.getMyStudent()

    if (!result.exists) {
        router.push('/student/register')
        return
    }
}
})
</script>

<template>
  <div class="container center-fluid" v-if="!credential_store.isAuthenticated">
    <h1>Please login to access the dashboard.</h1>

    <RouterLink to="/login" class="btn btn-success me-2">
      Login
    </RouterLink>

    <RouterLink to="/register" class="btn btn-warning text-dark">
      Register
    </RouterLink>
  </div>

  <div class="container center-fluid" v-else>
      <div v-if="userRole === 'admin'">
          <h1>Admin Dashboard</h1>
          <h3>Dashboard Stats</h3>
          <div class="row mb-4 text-center">

          <div class="col">
            <div class="card p-3">
              <h5>Companies</h5>
              <h3>{{ stats.total_companies }}</h3>
            </div>
          </div>

          <div class="col">
            <div class="card p-3">
              <h5>Students</h5>
              <h3>{{ stats.total_students }}</h3>
            </div>
          </div>

          <div class="col">
            <div class="card p-3">
              <h5>Drives</h5>
              <h3>{{ stats.total_drives }}</h3>
            </div>
          </div>

          <div class="col">
            <div class="card p-3">
              <h5>Applications</h5>
              <h3>{{ stats.total_applications }}</h3>
            </div>
          </div>

        </div>
          <div>
            <h3>Companies</h3>  
            <Companies :searchQuery="props.searchQuery" />
          </div>
          <div>
            <h3>Students</h3>
            <Students :searchQuery="props.searchQuery" />
          </div>
          <div>
            <h3>Placement Drives</h3>
            <PlacementDrives />
          </div>
          <div>
            <h3>Applications</h3>
            <Applications />
          </div>
      </div>

      <div v-else-if="userRole === 'company'">
          <h1>Company Dashboard</h1>
            <div v-if="waitingApproval">
                <h3>Your company profile is pending admin approval.</h3>
                <p>Please wait until the administrator approves your company.</p>

                          <button class="btn btn-danger mb-3" @click="credential_store.clearCredential(); router.push('/login')">
            Logout
          </button>
            </div>


            <div v-else>
              <RouterLink
                  v-if="credential_store.getUserRole() === 'company'"
                  to="/drives/create"
                  class="btn btn-success mb-3"
                >
                Create New Drive
                </RouterLink>

                <div>
                  <h3>Placement Drives</h3>
                  <PlacementDrives />
                </div>

            </div>
      </div>

      <div v-else-if="userRole === 'student'">
          <h1>Student Dashboard</h1>
          <div>
            <h3>Placement Drives</h3>
            <PlacementDrives />
          </div>
          <div>
            <h3>Applications</h3>
            <Applications />
          </div>
      </div>
  </div>
</template>
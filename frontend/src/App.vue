<script setup>
import { RouterLink, RouterView } from 'vue-router';
import { useMessageStore } from '@/stores/message';
import { computed } from 'vue';
import { useCredentialStore } from '@/stores/auth';
import router from './router';

const credential_store = useCredentialStore();

const displayUserEmail = computed(() => {
  return credential_store.getUserEmail();
});

const message_store = useMessageStore();

const ErrorMessage = computed(() =>{
  return message_store.errorMessage;
});

function logout() {
  credential_store.clearCredential();
  message_store.updateErrorMessage('Logged out successfully!');
  router.push('/login');
  // localStorage.removeItem('token');
  // localStorage.removeItem('user_email');
  // localStorage.removeItem('user_role');
}
import { ref } from 'vue'

const searchQuery = ref('')

</script>

<template>
  <div class="container-fluid">
    <nav class="navbar navbar-expand-lg navbar-light bg-light">
    <div class="container-fluid">
      <RouterLink class="navbar-brand" to="/">Placement Portal</RouterLink>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>
        <div class="collapse navbar-collapse" id="navbarSupportedContent">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0">
            <li class="nav-item" v-if = "!credential_store.isAuthenticated">
              <RouterLink class="btn btn-success me-2" to="/login">Login</RouterLink>
            </li>
            <li class="nav-item" v-if = "!credential_store.isAuthenticated">
              <RouterLink class="btn btn-warning text-dark" to="/register">Register</RouterLink>
            </li>
            <li class="nav-item" v-if = "credential_store.isAuthenticated">
              <p class="text">Welcome, {{ displayUserEmail }}!</p>
            </li>
            <li class="nav-item" v-if="credential_store.getUserRole() === 'student'">
              <RouterLink class="nav-link" to="/applications/history">
                Application History
              </RouterLink>
            </li>
            <li class="nav-item" v-if = "credential_store.isAuthenticated">
              <a class="btn btn-danger text-white"  @click="logout">Logout</a> <!-- you can also create router link for logout if you have a separate logout page, but here we are just calling the logout function on click --> 
            </li>
            <li class="nav-item" v-if="credential_store.getUserRole() === 'student'">
              <RouterLink class="btn btn-warning text-dark" to="/student/register">
                Update Profile
              </RouterLink>
            </li>
          </ul>
          <form class="d-flex mx-auto" v-if="credential_store.getUserRole() !== 'company'">
            <input class="form-control me-2" type="search" placeholder="Search" aria-label="Search" v-model="searchQuery">
            <button class="btn btn-outline-success" type="submit">Search</button>
          </form>
        </div>
    </div>
    </nav>

    <div class="container-fluid">
      <p class="text-center mt-3" v-if="ErrorMessage">{{ ErrorMessage }}</p>
    </div>

    <RouterView :searchQuery="searchQuery" />

  </div>
</template>


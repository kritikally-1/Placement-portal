import {ref, computed} from 'vue';
import { defineStore } from 'pinia';

export const useCredentialStore = defineStore('credentialStore', () => {
    const auth_token = ref(localStorage.getItem('auth_token') || null );
    const user_email = ref(JSON.parse(localStorage.getItem('user_email')) || null);
    const user_role = ref(JSON.parse(localStorage.getItem('user_role')) || null);

    const isAuthenticated = computed(() => {return auth_token.value !== null});

    function setCredential(token, email, role,) {
        localStorage.setItem('auth_token', token);
        localStorage.setItem('user_email', JSON.stringify(email));
        localStorage.setItem('user_role', JSON.stringify(role));
        auth_token.value = token;
        user_email.value = email;
        user_role.value = role;

    }

    function clearCredential() {
        localStorage.removeItem('auth_token');
        localStorage.removeItem('user_email');
        localStorage.removeItem('user_role');
        auth_token.value = null;
        user_email.value = null;
        user_role.value = null;
    }

    function getAuthToken() {
        return auth_token.value;
    }

    function getUserEmail() {
        return user_email.value  ? user_email.value : null;
    }

    function getUserRole() {
        return user_role.value ? user_role.value[0] : null;
    }

    return { isAuthenticated, setCredential, clearCredential, getUserEmail, getUserRole, getAuthToken}
})


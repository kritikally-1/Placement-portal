<template>
    <div class="container-fluid">
        <div class="row justify-content-center">
            <div class= "col-6">
                <h1 class="text-center">Login</h1>
                <form v-on:submit.prevent="login">
                    <div class="mb-3">
                        <label for="exampleInputEmail1" class="form-label">Email address</label>
                        <input type="email" class="form-control" id="exampleInputEmail1" aria-describedby="emailHelp" v-model="email" >
                        <div id="emailHelp" class="form-text">We'll never share your email with anyone else.</div>
                    </div>
                    <div class="mb-3">
                        <label for="Password1" class="form-label">Password</label>
                        <input type="password" class="form-control" id="Password1" aria-describedby="passwordHelp" v-model= "password" @input="validatePassword">
                        <div id="passwordHelp" class="form-text" >{{ passwordError }}</div>
                    </div>
                    <button type="submit" class="btn btn-primary">Submit</button>
                </form>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useMessageStore } from '@/stores/message';
import { useCredentialStore } from '@/stores/auth';

const message_store = useMessageStore();
const credential_store = useCredentialStore();

const router = useRouter();
const email = ref('');
const password = ref('');

const passwordError = ref('');

const validatePassword = () => {
    if (password.value.length < 8) {
        passwordError.value = 'Password must be at least 8 characters long.';
        return false;
    } else {
        passwordError.value = '';
        return true;
    }
}

async function login(){
    if (!validatePassword()) {
        message_store.updateErrorMessage('Password must be at least 8 characters long.');
        return;
    }
    
    if (email.value === '' || password.value === '') {
        message_store.updateErrorMessage('Please fill in all fields.');
        return;
    }

    // user is an object here
    const user = {
        email: email.value,
        password: password.value
    };

    const response = await fetch("http://127.0.0.1:5000/api/login", {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(user)
    });

    console.log(response);

    if (!response.ok) {
        const errorData = await response.json();
        console.error(errorData);
        // alert(`Login failed: ${errorData.message}`);
        message_store.updateErrorMessage(errorData.message);
        return;        
    }
    else {
        const data = await response.json();
        console.log(data);

        credential_store.setCredential(
            data.user_details.auth_token,
            data.user_details.email,
            data.user_details.roles
        );

        message_store.updateErrorMessage(data.message);
        
        router.push('/');
    }
}

</script>
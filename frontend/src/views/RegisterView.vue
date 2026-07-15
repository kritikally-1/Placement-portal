<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useMessageStore } from '@/stores/message';

const message_store = useMessageStore();

const router = useRouter();

const email = ref('');
const password = ref('');
const role = ref(''); 

const checkEmailMessage = ref('');

function checkEmailAvailability() {
    if (email.value.includes('@') && email.value.includes('.')) {
        fetch ("http://127.0.0.1:5000/api/check_email", {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email: email.value })
        }).then(response => {
            if (response.ok){
                return response.json();
            } 
            else {
                console.error("Error checking email availability");
            }
        }).then(data => {
            if (data.available) checkEmailMessage.value = "Email is available";
            else checkEmailMessage.value = "Email is already taken";
        })
    }
    else {
        checkEmailMessage.value = "Please enter a valid email address";
    }
}  

const passwordError = ref('');
function validatePassword() {
    if (password.value.length < 8) {
        passwordError.value = 'Password must be at least 8 characters long.';
        return false;
    } else {
        passwordError.value = '';
        return true;
    }    
}

async function register() {
    if (!validatePassword()) {
        message_store.updateErrorMessage('Password must be at least 8 characters long.');
        return;
    }
    if (checkEmailMessage.value != "Email is available") {
        message_store.updateErrorMessage('Please enter a valid and available email address.');
        return;
    }
    if (role.value === '' || (role.value !== 'student' && role.value !== 'company')) {
        message_store.updateErrorMessage('Please select a role.');
        return;
    }



    const user = {
        email: email.value,
        password: password.value,
        role: role.value
    };

    const response = await fetch("http://127.0.0.1:5000/api/register", {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(user)
    });

    if (!response.ok){
        const errorData = await response.json();
        console.error(errorData);
        message_store.updateErrorMessage(errorData.message);
        return;
    }
    else {
        const data = await response.json();
        console.log(data);
        message_store.updateErrorMessage(data.message);
        router.push('/login');
    }
}


</script>



<template>
    <div class="container-fluid">
        <div class="row justify-content-center">
            <div class= "col-6">
                <h1 class="text-center">Register</h1>
                <form v-on:submit.prevent="register">
                    <div class="mb-3">
                        <label for="exampleInputEmail1" class="form-label">Email address</label>              
                        <input type="email" class="form-control" id="exampleInputEmail1" aria-describedby="emailHelp" v-model="email" @input="checkEmailAvailability">
                        <!-- @blur in email input field to check email availability when user moves away from the field -->
                        <div id="emailHelp" class="form-text" v-if="checkEmailMessage">{{ checkEmailMessage }}</div>
                    </div>
                    <div class="mb-3">
                        <label for="Password1" class="form-label">Password</label>
                        <input type="password" class="form-control" id="Password1" aria-describedby="passwordHelp" v-model= "password" @input="validatePassword">
                        <div id="passwordHelp" class="form-text" v-if="passwordError">{{ passwordError }}</div>
                    </div>
                    <div >
                        <div class="form-check">
                            <input class="form-check-input" type="radio" name="role" v-model="role" id="radioDefault1" value="student">
                            <label class="form-check-label" for="radioDefault1">
                                Student
                            </label>
                        </div>
                        <div class="form-check">
                            <input class="form-check-input" type="radio" name="role" v-model="role" id="radioDefault2" value="company">
                            <label class="form-check-label" for="radioDefault2">
                                Company
                            </label>
                        </div>
                    </div>
                    <button type="submit" class="btn btn-primary">Submit</button>
                </form>
            </div>
        </div>
    </div>
</template>
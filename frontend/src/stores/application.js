import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";





export const useApplicationStore = defineStore('applicationStore', () => {
    async function getApplications() {
        const credential_store = useCredentialStore();
        const response = await fetch('http://127.0.0.1:5000/api/applications', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch applications');
        }   
        const data = await response.json();
        return data;
    }

    async function getApplicationById(applicationId) {
        const credential_store = useCredentialStore();
        const response = await fetch(`http://127.0.0.1:5000/api/applications/${applicationId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch application');
        }

        const data = await response.json();
        return data;
    }
    

    return { getApplications, getApplicationById }

    
});
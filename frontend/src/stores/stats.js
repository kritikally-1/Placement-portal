import { defineStore } from 'pinia';
import { useCredentialStore } from '@/stores/auth';



export const useStatsStore = defineStore('statsStore', () => {
    async function getAdminStats() {
        const credential_store = useCredentialStore();

        const response = await fetch('http://127.0.0.1:5000/api/admin/stats', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch admin stats');
        }

        const data = await response.json();
        return data;


    }
    return {getAdminStats}
})
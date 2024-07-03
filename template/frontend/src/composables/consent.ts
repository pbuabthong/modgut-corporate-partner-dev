import axios from 'axios'

export function useConsent() {
    async function getConsentInfo(id: number) {
        const params = { params: { user_id: id } }
        const result = await axios.get('/api/consent/info', params)
        return result.data
    }

    return {
        getConsentInfo
    }
}

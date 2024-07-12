import axios from 'axios'

export function useConsent() {
    async function getConsentInfo(id: number, test_kit_code?: String) {
        const params = { params: { user_id: isNaN(id) ? undefined : id, test_kit_code: test_kit_code } }
        const result = await axios.get('/api/consent/info', params)
        return result.data
    }

    return {
        getConsentInfo
    }
}

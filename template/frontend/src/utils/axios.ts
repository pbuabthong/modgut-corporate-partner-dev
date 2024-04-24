import axios from 'axios'

const pendingRequests = new Map()

/**
 * Axios interceptor to cancel duplicate requests
 */

function setup() {
  axios.interceptors.request.use(
    (config) => {
      const requestKey = `${config.url}&${config.method}&${JSON.stringify(config.data)}`
      if (pendingRequests.has(requestKey)) {
        // If this request is currently pending, cancel it
        config.cancelToken = new axios.CancelToken((cancel) =>
          cancel(`Duplicate request: ${requestKey}`)
        )
      } else {
        // Otherwise, add this request to the pending requests
        pendingRequests.set(requestKey, config)
      }
      return config
    },
    (error) => {
      return Promise.reject(error)
    }
  )

  axios.interceptors.response.use(
    (response) => {
      const requestKey = `${response.config.url}&${response.config.method}&${JSON.stringify(
        response.config.data
      )}`
      // Remove this request from the pending requests
      pendingRequests.delete(requestKey)
      return response
    },
    (error) => {
      if (axios.isCancel(error)) {
        console.log('Request canceled', error.message)
      } else {
        return Promise.reject(error)
      }
    }
  )
}

export default setup

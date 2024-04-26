/**
 * Axios interceptor to cancel duplicate requests
 */

import axios, { InternalAxiosRequestConfig } from 'axios'

const pendingRequests = new Map()

function getRequestKey(config: InternalAxiosRequestConfig) {
  return `${config.url}&${config.method}&${JSON.stringify(config.data)}`
}

function setup() {
  axios.interceptors.request.use(
    (config) => {
      const requestKey = getRequestKey(config)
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
      const requestKey = getRequestKey(response.config)
      // Remove this request from the pending requests
      pendingRequests.delete(requestKey)
      return response
    },
    (error) => {
      if (!error.config) return Promise.reject(error)
      const requestKey = getRequestKey(error.config)
      // Remove this request from the pending requests
      pendingRequests.delete(requestKey)
      if (!axios.isCancel(error)) return Promise.reject(error)
    }
  )
}

export default setup

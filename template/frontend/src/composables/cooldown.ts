import { ref } from 'vue'

export function useCooldown(seconds: number = 30) {
  const counter = ref(0)

  function startCooldown() {
    counter.value = seconds
    const interval = setInterval(() => {
      counter.value--
      if (counter.value === 0) clearInterval(interval)
    }, 1000)
  }

  return { counter, startCooldown }
}

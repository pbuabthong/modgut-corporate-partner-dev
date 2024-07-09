import { ref, reactive, computed, watch } from 'vue'
import { IMasterForm } from '@/types/form'
import { useMasterCode } from '@/composables/mastercode'
import { IMasterCode } from '@/types/data'
import { MASTER_CODE_INIT_STATE } from '@/defaults/partner'
import { createChoices } from '@/utils/form'

export function useMasterCodeForm() {
  const { setBusinessOptions, getMasterCode, BUSINESSES_OPTIONS, insertMasterCodeDT } =
    useMasterCode()

  const masterCodeFormData = ref<IMasterCode>({ ...MASTER_CODE_INIT_STATE })
  const DISTRIBUTOR_OPTIONS = ref([])

  const currentBusiness = computed(() => masterCodeFormData.value.business)
  const currentDistributor = computed(() => masterCodeFormData.value.distributor)
  const currentPackages = ref([])

  const fields = reactive<IMasterForm>({
    business: {
      dataKey: 'business',
      label: 'title.business',
      type: 'dropdown',
      options: BUSINESSES_OPTIONS.value,
      span: 'tw-col-span-12',
      required: true,
    },
    distributor: {
      dataKey: 'distributor',
      label: 'title.distributor',
      type: 'dropdown',
      options: DISTRIBUTOR_OPTIONS.value,
      span: 'tw-col-span-12',
      required: true,
    },
    packages: {
      dataKey: 'packages',
      label: 'title.package',
      type: 'tags',
      disabled: true,
      span: 'tw-col-span-12',
      required: true,
    },
  })

  async function init() {
    const result = await getMasterCode()
    setBusinessOptions(result)
  }
  init()

  watch(BUSINESSES_OPTIONS, () => (fields.business.options = BUSINESSES_OPTIONS.value))
  watch(
    () => currentBusiness.value,
    () => {
      if (currentBusiness.value) {
        masterCodeFormData.value.distributor = ''
        // get distributor options
        const selectedBusiness = BUSINESSES_OPTIONS.value.find(
          (item) => item.label === currentBusiness.value
        )?.distributors
        const disOptions = createChoices(selectedBusiness)
        // set distributor options
        fields.distributor.options = disOptions
      } else if (!currentBusiness.value) {
        fields.distributor.options = []
      }
    }
  )
  watch(
    () => [currentBusiness.value, currentDistributor.value],
    () => {
      if (currentBusiness.value && currentDistributor.value) {
        currentPackages.value = BUSINESSES_OPTIONS.value.find(
          (item) => item.label === currentBusiness.value
        )?.packages
      } else {
        currentPackages.value = []
      }
    }
  )

  return { fields, masterCodeFormData, currentPackages, insertMasterCodeDT }
}

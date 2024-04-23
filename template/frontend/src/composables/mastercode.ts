import { ref } from 'vue'
import axios from 'axios'
import { IChoice } from '@/types'
import { IMasterCode, IMasterCodeDT } from '@/types/data'
export function useMasterCode() {
  const BUSINESSES_OPTIONS = ref<IChoice[]>([])

  async function getMasterCode() {
    const result = await axios.get(`/api/partner/mastercode`)
    return result.data['master_code'] as IMasterCode[]
  }
  
  function setBusinessOptions(mastercodes: IMasterCode[]) {
    const uniqueBusOptions = mastercodes.reduce((acc: IChoice[], item: IMasterCode) => {
      const existingBusOption = acc.find((option) => option.label === item.business)
      if (!existingBusOption) {
        acc.push({
          label: item.business,
          value: item.business,
          distributors: [item.distributor],
          packages: item.packages,
        })
      }
      else{
        existingBusOption.distributors.push(item.distributor)
      }
      return acc;
    }, [])

    BUSINESSES_OPTIONS.value.splice(0, BUSINESSES_OPTIONS.value.length, ...uniqueBusOptions)
  }

  function insertMasterCodeDT(mastercodes: IMasterCode[]) {
    const mastercodeDT = mastercodes.map((mastercode) => {
      return {
        id: mastercode.id,
        business: mastercode.business,
        distributor: mastercode.distributor,
        packages: mastercode.packages,
      }
    })
    return mastercodeDT as IMasterCodeDT[]
  }

  return { setBusinessOptions, BUSINESSES_OPTIONS, getMasterCode, insertMasterCodeDT }
}

<template>
  <div v-if="isInitLoading" class="tw-flex tw-gap-3">
    <div class="loading-tag">&nbsp;</div>
    <div class="loading-tag">&nbsp;</div>
  </div>
  <template v-else>
    <div class="tw-max-w-[32rem]">
      <Tags
        :texts="displayRoleNames"
        :maxWidth="12"
        :menus="tagMenus"
        interactable
        overlayMenu
        @clickMenu="handleClickMenu"
        @interact="selectTag"
      />
    </div>
    <div class="tw-flex tw-mt-3">
      <button
        v-if="addAble"
        @click="openAddModal"
        v-tooltip="t('action.addDisplayRole')"
        class="c-btn-pen-light tw-cursor-pointer tw-flex tw-items-center tw-justify-center tw-text-sm tw-py-1 tw-px-6 tw-rounded-full"
      >
        <i class="fa-solid fa-plus"></i>
      </button>
      <div v-else class="tw-text-slate-500 tw-text-xs">
        * {{ t('instruction.cannotAddDisplayRole', { role: systemRoleName }) }}
      </div>
    </div>
  </template>

  <!-- Create Dialog -->
  <Dialog
    ref="addDialog"
    v-model:visible="adding"
    noLabel="common.cancel"
    yesLabel="common.save"
    :header="t('action.addDisplayRole')"
    :disabled="isLoading"
    icon="fa-solid fa-circle-plus"
    :closeOnConfirm="false"
    @confirm="addDisplayRole"
    @close="reset"
  >
    <InputBox
      id="add-display-role-input"
      :label="t('permission.p1')"
      v-model="displayRole.name"
      v-model:invalid="validationState.state"
      v-model:errorMessage="validationState.message"
    ></InputBox>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
  </Dialog>

  <!-- Edit Dialog -->
  <Dialog
    ref="editDialog"
    v-model:visible="editing"
    noLabel="common.cancel"
    yesLabel="common.save"
    :header="t('action.editDisplayRole')"
    :disabled="isLoading"
    icon="fa-solid fa-pen-to-square"
    :closeOnConfirm="false"
    @confirm="editDisplayRole"
    @close="reset"
  >
    <InputBox
      id="edit-display-role-input"
      :label="t('permission.p1')"
      v-model="displayRole.name"
      v-model:invalid="validationState.state"
      v-model:errorMessage="validationState.message"
    ></InputBox>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
  </Dialog>

  <!-- Delete Dialog -->
  <Dialog
    ref="removeDialog"
    v-model:visible="removing"
    type="warn"
    :disabled="isLoading"
    icon="fa-solid fa-pen-to-square"
    @confirm="removeDisplayRole"
    @close="reset"
  >
    <div class="tw-text-center">
      <div class="tw-font-medium tw-pb-2">{{ t('instruction.confirmDeleteDisplayRole[0]') }}</div>
      <div>{{ t('instruction.confirmDeleteDisplayRole[1]') }}</div>
    </div>
  </Dialog>

  <!-- Error Dialog -->
  <Dialog v-model:visible="dialogMessage.isShown" type="error" no-label="common.close" onlyClose>
    <div class="tw-text-center">
      <div class="tw-font-medium">{{ dialogMessage.message }}</div>
    </div>
  </Dialog>
</template>
<script setup lang="ts">
import { PropType, computed, reactive, ref } from 'vue'

import Tags from '@/components/Tags.vue'
import Dialog from '@/components/Dialog.vue'
import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'

import { IDisplayRole } from '@/types/data'

const props = defineProps({
  displayRoleList: { type: Array as PropType<IDisplayRole[]>, required: true },
  systemRoleName: { type: String, required: true },
  addAble: { type: Boolean, default: true },
  isInitLoading: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

// Dialog ----------------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'
import { getCSRFConfig } from '@/utils/auth'
import { validateRoleName } from '../validators/role'
import { IValidationState } from '@/types/form'
import { VALIDATION_STATE_INIT_STATE } from '@/defaults/form'

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage, resetDisplayMessage } = useDisplayMessage()
const { displayMessage: dialogMessage, resetDisplayMessage: resetDialogMessage } =
  useDisplayMessage()

const DISPLAY_ROLE_INIT_STATE: IDisplayRole = { name: '', deletable: true }

const adding = ref(false)
const editing = ref(false)
const removing = ref(false)

const displayRoles = ref<IDisplayRole[]>([])
const displayRole = ref<IDisplayRole>({ ...DISPLAY_ROLE_INIT_STATE })
const oldDisplayRoleName = ref('')

const addDialog = ref()
const editDialog = ref()
const removeDialog = ref()

const validationState = reactive<IValidationState>({ ...VALIDATION_STATE_INIT_STATE })

const displayRoleNames = computed(() => displayRoles.value.map((role) => role.name))

async function addDisplayRole() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Reset display message
    displayMessage.value.isShown = false

    // Validate role name
    const validation = validateRoleName(displayRole.value.name)
    if (validation.error) throw validation.error

    // Send request
    const body = {
      display_role: displayRole.value.name,
      system_role: props.systemRoleName,
    }
    await axios.post('/api/staff_account/role/display', body, getCSRFConfig())

    // On success, add new role to `displayRoles` and close dialog
    displayRoles.value.push(displayRole.value as IDisplayRole)
    displayRole.value = { ...DISPLAY_ROLE_INIT_STATE }
    addDialog.value?.handleClose()
  } catch (error) {
    console.error(error)
    if (error instanceof ValidationError) {
      validationState.state = true
      validationState.message = error.message
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
      displayMessage.value.isShown = true
    } else {
      displayMessage.value.message = t('error.unknown')
      displayMessage.value.isShown = true
    }
  } finally {
    setLoading(false)
  }
}

async function editDisplayRole() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Validate role name
    const validation = validateRoleName(displayRole.value.name)
    if (validation.error) throw validation.error

    // Send request
    const body = {
      new_display_role: displayRole.value.name,
      display_role: oldDisplayRoleName.value,
      system_role: props.systemRoleName,
    }
    await axios.put('/api/staff_account/role/display', body, getCSRFConfig())

    // On success, update role name in `displayRoles` and close dialog
    displayRoles.value[tagIndex.value] = displayRole.value as IDisplayRole
    displayRole.value = { ...DISPLAY_ROLE_INIT_STATE }
    editDialog.value?.handleClose()
  } catch (error) {
    console.error(error)
    if (error instanceof ValidationError) {
      validationState.state = true
      validationState.message = error.message
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
      displayMessage.value.isShown = true
    } else {
      displayMessage.value.message = t('error.unknown')
      displayMessage.value.isShown = true
    }
  } finally {
    setLoading(false)
  }
}

async function removeDisplayRole() {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send request
    await axios.delete(`/api/staff_account/role/display`, {
      data: {
        display_role: displayRole.value.name,
        system_role: props.systemRoleName,
      },
      ...getCSRFConfig(),
    })

    // On success, remove role name in `displayRoles`
    displayRoles.value.splice(tagIndex.value, 1)
  } catch (error) {
    console.error(error)
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      dialogMessage.value.message = e.isI18n ? t(e.message) : e.message
      dialogMessage.value.isShown = true
    } else {
      dialogMessage.value.message = t('error.unknown')
      dialogMessage.value.isShown = true
    }
  } finally {
    setLoading(false)
  }
}

// Reset everything when dialog is closed
function reset() {
  displayRole.value = { ...DISPLAY_ROLE_INIT_STATE }
  resetDisplayMessage()
  resetDialogMessage()
  // Reset validation state
  validationState.state = false
  validationState.message = ''
}

// Init `displayRoles` value with system role name at first
displayRoles.value = props.displayRoleList || []

// ------------------------------------------------------

// Tag Menus -------------------------------------------

const tagMenus = computed(() => {
  const disabledDeleteIndexes = displayRoles.value
    .map((role, index) => (role.deletable ? -1 : index))
    .filter((index) => index !== -1)
  return [
    { label: t('action.edit'), icon: 'fa-solid fa-pen-to-square', emitKey: 'edit' },
    {
      label: t('action.delete'),
      icon: 'fa-solid fa-trash',
      emitKey: 'remove',
      disabledIndexes: disabledDeleteIndexes,
    },
  ]
})

const tagIndex = ref()

function handleClickMenu(key: string) {
  switch (key) {
    case 'edit':
      oldDisplayRoleName.value = displayRole.value.name
      return (editing.value = !editing.value)
    case 'remove':
      return (removing.value = !removing.value)
  }
}

function openAddModal() {
  displayRole.value = { ...DISPLAY_ROLE_INIT_STATE }
  adding.value = !adding.value
}

function selectTag(text: string, index: number) {
  const selectedDisplayRole = displayRoles.value.find((role) => role.name === text)
  displayRole.value = selectedDisplayRole
    ? { ...selectedDisplayRole }
    : { ...DISPLAY_ROLE_INIT_STATE }
  tagIndex.value = index
}

// ------------------------------------------------------
</script>

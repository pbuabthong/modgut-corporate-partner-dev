<template>
  <div class="tw-max-w-[32rem]">
    <Tags
      :texts="displayRoles"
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
  </div>
  <!-- Create Dialog -->
  <Dialog
    ref="addDialog"
    v-model:visible="adding"
    noLabel="common.cancel"
    yesLabel="common.save"
    :header="t('action.addDisplayRole')"
    :closeOnConfirm="false"
    :disabled="isLoading"
    icon="fa-solid fa-circle-plus"
    @confirm="addDisplayRole"
    @close="displayRole = ''"
  >
    <InputBox
      id="add-display-role-input"
      :label="t('permission.p1')"
      v-model="displayRole"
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
    icon="fa-solid fa-pen-to-square"
    @confirm="editDisplayRole"
    @close="displayRole = ''"
  >
    <InputBox
      id="edit-display-role-input"
      :label="t('permission.p1')"
      v-model="displayRole"
    ></InputBox>
  </Dialog>
  <!-- Delete Dialog -->
  <Dialog
    ref="removeDialog"
    v-model:visible="removing"
    type="warning"
    icon="fa-solid fa-pen-to-square"
    @confirm="removeDisplayRole"
    @close="displayRole = ''"
  >
    <div class="tw-text-center">
      <div class="tw-font-semibold tw-pb-2">{{ t('instruction.confirmDeleteDisplayRole[0]') }}</div>
      <div>{{ t('instruction.confirmDeleteDisplayRole[1]') }}</div>
    </div>
  </Dialog>
</template>

<script setup lang="ts">
import { PropType, reactive, ref } from 'vue'

import Tags from '@/components/Tags.vue'
import Dialog from '@/components/Dialog.vue'
import InputBox from '@/components/InputBox.vue'
import Message from 'primevue/message'

const props = defineProps({
  displayRoleList: { type: Array as PropType<string[]>, required: true },
  systemRoleName: { type: String, required: true },
  addAble: { type: Boolean, default: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const adding = ref(false)
const editing = ref(false)
const removing = ref(false)

const tagIndex = ref()

function handleClickMenu(key: string) {
  switch (key) {
    case 'edit':
      return (editing.value = !editing.value)
    case 'remove':
      return (removing.value = !removing.value)
  }
}

function openAddModal() {
  adding.value = !adding.value
}

function selectTag(text: string, index: number) {
  tagIndex.value = index
  displayRole.value = text
}

// Loading State ---------------------------------------

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// ------------------------------------------------------

// Dialog ------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'
import { getCSRFConfig } from '@/utils/auth'
import { getResponseErrorMessage } from '@/utils/error'
import { validateRoleName } from '../validators/role'
import { IValidationState } from '@/types/form'
import { VALIDATION_STATE_INIT_STATE } from '@/defaults/form'

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

const displayRole = ref('')
const displayRoles = ref<string[]>([])

const addDialog = ref()
const editDialog = ref()
const removeDialog = ref()

const validationState = reactive<IValidationState>({ ...VALIDATION_STATE_INIT_STATE })

async function addDisplayRole() {
  try {
    displayMessage.value.isShown = false
    setLoading(true)
    // Validate role name
    const validation = validateRoleName(displayRole.value)
    if (validation.error) throw validation.error
    // Send request
    const body = {
      display_role: displayRole.value,
      system_role: props.systemRoleName,
    }
    await axios.post('/api/staff_account/role/display', body, getCSRFConfig())
    // On success, add new role to `displayRoles` and close dialog
    displayRoles.value.push(displayRole.value)
    displayRole.value = ''
    addDialog.value?.handleClose()
  } catch (error) {
    if (error instanceof ValidationError) {
      validationState.state = true
      validationState.message = error.message
    } else if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.isI18n ? t(e.message) : e.message
      displayMessage.value.isShown = true
    } else {
      // TODO: handle error
      console.error(error)
    }
  } finally {
    setLoading(false)
  }
}

function editDisplayRole() {
  displayRoles.value[tagIndex.value] = displayRole.value
}

async function removeDisplayRole() {
  try {
    // Send request
    await axios.delete(`/api/staff_account/role/display`, {
      data: {
        display_role: displayRole.value,
        system_role: props.systemRoleName,
      },
      ...getCSRFConfig(),
    })
    displayRoles.value.splice(tagIndex.value, 1)
  } catch (error) {
    // TODO: handle error
    console.error(error)
  }
}

// Init `displayRoles` value with system role name at first
displayRoles.value = props.displayRoleList || []

// ------------------------------------------------------

// Tag Menus -------------------------------------------

const tagMenus = [
  { label: t('action.edit'), icon: 'fa-solid fa-pen-to-square', emitKey: 'edit' },
  { label: t('action.delete'), icon: 'fa-solid fa-trash', emitKey: 'remove', disabledIndexes: [0] },
]

// ------------------------------------------------------
</script>

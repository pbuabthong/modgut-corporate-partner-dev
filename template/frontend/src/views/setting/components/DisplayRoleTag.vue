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
      class="tw-mb-3"
    />
  </div>
  <div class="tw-flex">
    <button
      v-if="addAble"
      @click="openAddModal"
      v-tooltip="t('action.addDisplayRole')"
      class="c-btn-pen-light tw-cursor-pointer tw-flex tw-items-center tw-justify-center tw-text-sm tw-py-1 tw-px-6 tw-rounded-full"
    >
      <i class="fa-solid fa-plus"></i>
    </button>
  </div>
  <Dialog
    v-model:visible="saving"
    :noLabel="t('common.cancel')"
    :yesLabel="t('common.save')"
    :header="t('action.addDisplayRole')"
    icon="fa-solid fa-circle-plus"
    @confirm="addDisplayRole"
    @close="displayRole = ''"
  >
    <InputBox
      id="add-display-role-input"
      :label="t('permission.p1')"
      v-model="displayRole"
    ></InputBox>
  </Dialog>
  <Dialog
    v-model:visible="edit"
    :noLabel="t('common.cancel')"
    :yesLabel="t('common.save')"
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
  <Dialog
    v-model:visible="remove"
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
import { ref } from 'vue'

import Tags from '@/components/Tags.vue'
import Dialog from '@/components/Dialog.vue'
import InputBox from '@/components/InputBox.vue'

const props = defineProps({
  displayRoleList: { type: Object, required: true },
  addAble: { type: Boolean, default: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const saving = ref(false)
const edit = ref(false)
const remove = ref(false)
const tagIndex = ref()

function handleClickMenu(key: string) {
  switch (key) {
    case 'edit':
      return (edit.value = !edit.value)
    case 'remove':
      return (remove.value = !remove.value)
  }
}

function openAddModal() {
  saving.value = !saving.value
}

function selectTag(text: string, index: number) {
  tagIndex.value = index
  displayRole.value = text
}

// Display Role Data ------------------------------------

const displayRole = ref('')
const displayRoles = ref<string[]>([])

for (let index in props.displayRoleList) {
  displayRoles.value.push(props.displayRoleList[index])
}

function addDisplayRole() {
  displayRoles.value.push(displayRole.value)
  displayRole.value = ''
}

function editDisplayRole() {
  displayRoles.value[tagIndex.value] = displayRole.value
}

function removeDisplayRole() {
  displayRoles.value.splice(tagIndex.value, 1)
}

// ------------------------------------------------------

// Tag Menus -------------------------------------------

const tagMenus = [
  {
    label: t('action.edit'),
    icon: 'fa-solid fa-pen-to-square',
    emitKey: 'edit',
  },
  {
    label: t('action.delete'),
    icon: 'fa-solid fa-trash',
    emitKey: 'remove',
  },
]

// ------------------------------------------------------
</script>

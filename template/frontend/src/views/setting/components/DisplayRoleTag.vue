<template>
  <Tags
    editable
    :texts="displayRoles"
    @editModal="editModal"
    @removeModal="removeModal"
    @interact="thisTag"
    class="tw-mb-3"
  />
  <span
    @click="addModal"
    class="tw-cursor-pointer tw-flex tw-items-center tw-text-sm tw-text-slate-500 tw-underline"
  >
    <i class="fa-solid fa-plus tw-mr-1"></i>
    {{ t('action.newDisplayRole') }}
  </span>
  <Dialog
    v-model:visible="saving"
    @newRole="addDisplayRole"
    noLabel="ยกเลิก"
    yesLabel="บันทึก"
    header="เพิ่มชื่อบทบาท"
    icon="fa-solid fa-circle-plus"
    interactType="add"
  >
  </Dialog>
  <Dialog
    v-model:visible="edit"
    @editRole="editDisplayRole"
    noLabel="ยกเลิก"
    yesLabel="บันทึก"
    header="แก้ไขชื่อบทบาท"
    :modelValue="tagText"
    icon="fa-solid fa-pen-to-square"
    interactType="edit"
  >
  </Dialog>
  <Dialog
    v-model:visible="remove"
    type="warning"
    icon="fa-solid fa-pen-to-square"
    interactType="remove"
    @removeRole="removeDisplayRole"
  >
    <div class="tw-text-center">
      <div class="tw-font-semibold tw-pb-2">ยืนยันการลบชื่อบทบาทนี้หรือไม่?</div>
      <div>ข้อมูลที่ถูกลบจะไม่สามารถกู้กลับคืนมาได้</div>
    </div>
  </Dialog>
</template>

<script setup lang="ts">
import { ref } from 'vue'

import Tags from '@/components/Tags.vue'
import Dialog from '@/components/Dialog.vue'

const props = defineProps({
  displayRoleList: { type: Object, required: true },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const saving = ref(false)
const edit = ref(false)
const remove = ref(false)
const tagIndex = ref()
const tagText = ref()

const displayRoles = ref<string[]>([])

for (let index in props.displayRoleList) {
  displayRoles.value.push(props.displayRoleList[index])
}

const addModal = () => {
  saving.value = !saving.value
}
const editModal = () => {
  edit.value = !edit.value
}
const removeModal = () => {
  remove.value = !remove.value
}

function addDisplayRole(n: string) {
  displayRoles.value.push(n)
}

function editDisplayRole(n: string) {
  displayRoles.value[tagIndex.value] = n
}

function removeDisplayRole() {
  displayRoles.value.splice(tagIndex.value, 1)
}

function thisTag(text: string, index: number) {
  tagIndex.value = index
  tagText.value = text
}
</script>

<template>
  <tags
    editable
    :texts="displayRoles"
    @editModal="editModal"
    @removeModal="removeModal"
    @interact="thisTag"
  ></tags>
  <Button
    label=""
    icon="fa-solid fa-circle-plus"
    class="tw-bg-amber-400 tw-w-7 tw-h-7 tw-mt-2 tw-pr-0 tw-pl-0"
    buttonType="circle"
    @click="addModal"
  >
  </Button>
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
import Tags from '@/components/Tags.vue'
import Button from '@/components/Button.vue'
import Dialog from '@/components/Dialog.vue'
import { ref } from 'vue'

const saving = ref(false)
const edit = ref(false)
const remove = ref(false)
const tagIndex = ref()
const tagText = ref()

const props = defineProps({
  displayRoleList: { type: Object, required: true },
})

const displayRoles = ref<string[]>([])

for (let index in props.displayRoleList) {
  displayRoles.value.push(props.displayRoleList[index])
}

const addModal = () => { saving.value = !saving.value }
const editModal = () => { edit.value = !edit.value }
const removeModal = () => { remove.value = !remove.value }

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

<template>
    <tags :texts = displayRoles></tags>
    <Button 
        label=""
        icon= "fa-solid fa-circle-plus"
        class="tw-bg-amber-400 tw-w-7 tw-h-7 tw-mt-2 tw-pr-0 tw-pl-0 "
        buttonType="circle"
        @click="addModal()">
    </Button>
    <Dialog 
        v-model:visible="saving" 
        @newRole="addDisplayRole" 
        :haveInputBox=true noLabel="ยกเลิก" 
        yesLabel="บันทึก"
        header="เพิ่มชื่อบทบาท"
        icon="fa-solid fa-circle-plus"
        >
    </Dialog>
</template>

<script setup lang="ts">
import Tags from '@/components/Tags.vue'
import Button from '@/components/Button.vue';
import Dialog from '@/components/Dialog.vue';
import {ref} from 'vue'

const saving = ref(false)

const props = defineProps({
    displayRoleList: {type: Object, required: true },
})

const displayRoles = ref<string[]>([])

for (let index in props.displayRoleList){
    displayRoles.value.push(props.displayRoleList[index])
}

function addModal(){
    saving.value = true
}

function addDisplayRole(n:string){
    displayRoles.value.push(n)
}
</script>
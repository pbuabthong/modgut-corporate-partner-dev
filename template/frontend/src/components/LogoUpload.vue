<template>
    <div 
    class="tw-relative tw-flex tw-h-2/3 tw-items-center tw-justify-center tw-flex-col sm:tw-w-auto tw-w-full" 
    :class="{'sm:tw-h-1/4 tw-h-4/4 sm:tw-mt-20':!logoStatus }" >
        <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-center tw-justify-center tw-w-full" :class="{'sm:tw-pb-2 tw-pb-20':!logoStatus}">
            <div class="tw-text-xl tw-mb-5 lg:tw-col-span-7 tw-col-span-12">โลโก้ (ตราสัญลักษณ์)</div>
            <SwitchToggler 
                v-model="logoStatus"
                @click="onlogoStatusChange()"
                onLabel="มี Logo"
                offLabel="ไม่มี Logo" 
                class="tw-justify-self-end lg:tw-col-span-5 tw-col-span-12 tw-mb-3">
            </SwitchToggler>
        </div>
        <div class="card tw-border-pri-900 tw-border-8 tw-rounded-xl tw-h-60 tw-w-full tw-flex tw-items-center tw-justify-center" v-if="logoStatus">
            <img class="tw-max-h-56" id="image" src="#" v-if="file" />
        </div>
        <div class="card tw-border-slate-600 tw-border-8 tw-rounded-xl tw-h-5 tw-w-full tw-items-center tw-justify-center" v-if="!logoStatus" :class="{'tw-hidden lg:tw-flex':!logoStatus}">
        </div>
        <div class="lg:tw-bg-gray-900/10 tw-rounded-full tw-w-20 tw-h-20 tw-flex tw-items-center tw-justify-center tw-bottom-0 tw-absolute">
        <Button 
            label=""
            id= "uploadBtn"
            buttonType="circle" 
            @click="selectImage()" 
            :icon= "file?'fa-solid fa-xmark':'fa-solid fa-arrow-up-from-bracket'"
            class="tw-bg-pri-900 tw-rounded-full"
            :class="{'tw-bg-slate-600 tw-hidden lg:tw-flex':!logoStatus}"
            :disabled="!logoStatus"
            >
        </Button>
        </div>
        <input type='file' id="imgInp" @change="onFileChanged" accept="image/*" hidden/>
    </div>
</template>

<script setup lang="ts">
import SwitchToggler from '@/components/SwitchToggler.vue'
import Button from '@/components/Button.vue'
import { nextTick, ref } from 'vue'

const logoStatus = ref(true)
const file = ref<File|null>()

function selectImage(){
    if (file.value) {
        file.value = null
        (document.getElementById("imgInp") as HTMLInputElement).value = ''
        const element = (document.getElementById("image") as HTMLImageElement)
        element.setAttribute("src", "")
    }
    else (document.getElementById("imgInp") as HTMLInputElement).click()

}

async function onFileChanged(_: Event){
    const files = (document.getElementById("imgInp") as HTMLInputElement).files
    if (!files) return 
        file.value = files[0]
    if (file.value) {
       // await setTimeout(() => 0);
        await nextTick()
        const element = (document.getElementById("image") as HTMLImageElement)
        element.setAttribute("src", URL.createObjectURL(file.value))
    }
}

function onlogoStatusChange(){
    if (logoStatus) {
        file.value = null
        const element = (document.getElementById("image") as HTMLImageElement)
        element.setAttribute("src", "")
    }
}
</script>

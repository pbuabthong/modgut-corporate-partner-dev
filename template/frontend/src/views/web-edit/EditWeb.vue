<template>
  <Container notitle>
    <Tab :data="tabConfig">

      <template #role>
        <Container bordered v-for="(title, keyTitle) in tabConfig.role.titles" :title="title.title" :icon="title.icon">
          <div v-for="(col, keyCol) in tableHeaders">
            <DataTable v-if="keyCol==keyTitle" :data="data" :headers="col" noorder :paginator="false" />
          </div>
        </Container>
      </template>
        
      <template #website>
        <Container bordered v-for="item in tabConfig.website.part" :title="item.title" :type="item.containerType">
          <template v-if="item.logoUpload===true" #left>
            <LogoUpload class="tw-mr-10 tw-z-10"/>
            <MainPartnerNameCard class="sm:tw-mt-3 tw-mt-20 sm:tw-mr-10 tw-mb-10 tw-z-0"/>
          </template>
          <template #right>
            <div class="tw-grid tw-grid-cols-12 tw-gap-3 sm:tw-mt-auto tw-mt-10">
            <div v-for="input in (item.inputBox)" :class="input.span">
            <InputBox
            :id="input.id"
            :type="input.type"
            :label="input.label"
            class="tw-mb-3"
            :modelValue = "input.id"
            @onPressEnter=""
             />
            </div>
          </div>
          </template>

          <ui class="tw-list-decimal">
          <template v-for="(question) in item.questions">
            <li  class="tw-mt-8 tw-mb-2"><label>{{ question.label }}</label></li>
            <div v-for="choice of question.choices" class="tw-items-center tw-ml-5 tw-mr-10 tw-gap-5 tw-flex tw-mb-2">
            <RadioButton 
              :name="choice"
              :value="choice"
            />
              <label :for="choice" class="tw-mb-0 sm:tw-ml-2">{{ choice }}</label>
            </div>
            <ui class="tw-list-decimal">
              <div v-for="subQuestion in question.subQuestions" class="tw-mt-5 tw-ml-5">
                <li class="tw-mb-2" ><label>{{ subQuestion.label }}</label></li>
                <div v-for="choice of subQuestion.choices" class="tw-flex tw-items-center tw-gap-5 sm:tw-ml-5 tw-mb-2 ">
                <RadioButton 
                :name="choice"
                :value="choice"/>
                <label :for="choice" class="tw-mb-0 sm:tw-ml-2 tw-flex tw-flex-row">{{ choice }}</label>
                </div>
              </div>
            </ui>
          </template>
        </ui>
      </Container>
      </template>
    </Tab>
  </Container>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Tab from '@/components/Tab.vue'
import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'
import LogoUpload from '@/components/LogoUpload.vue'
import InputBox from '@/components/InputBox.vue'
import MainPartnerNameCard from '@/components/MainPartnerNameCard.vue'
import RadioButton from 'primevue/radiobutton'
import { tabConfig } from './configs/editConfig'
import { tableData, tableHeaders } from './configs/tableConfig'

const data = ref(tableData)

</script>

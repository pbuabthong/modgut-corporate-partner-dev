<template>
    <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in fields" :class="field.span">
          <InputBox
            :id="(key as string)"
            :type="field.type"
            :options="field.options"
            :showFilter="field.showFilter"
            :required="field.required"
            :label="t(field.label)"
            v-model="data[field.dataKey]"
            :disabled="!isEditing"
            v-model:invalid="validationState[field.dataKey].state"
            v-model:errorMessage="validationState[field.dataKey].message"
          />
        </div>
    </div>
</template>
<script lang="ts" setup>
    import { ValidationError } from 'joi'
    import { computed, reactive, watch, PropType } from 'vue'
    import { useRoute } from 'vue-router'
    const route = useRoute()
    const EDITING_ROUTES = ['editProfile', 'editAccount']
    const isEditing = computed(() => EDITING_ROUTES.includes(route.name as string))
    
    import { useI18n } from 'vue-i18n'
    const { t } = useI18n()
    import { IAccountProfile } from '@/types/data'
    import { ACCOUNT_PROFILE_INITIATE_STATE } from '@/assets/default'
    const data = reactive<IAccountProfile>(ACCOUNT_PROFILE_INITIATE_STATE)
    const props = defineProps({
    data: { type: Object as PropType<IAccountProfile>, required: true },
    validationError: { type: Object as PropType<ValidationError>, default: {} },
    editable: { type: Boolean, default: false },
    })
    // Form config
    import { config } from '../configs/formConfig'
    const fields = reactive(config)
    import { isDirty, setDirty,  getInvalidKeys, setFormValidationStates } from '@/utils/form'
    watch(fields, () => isEditing && !isDirty && setDirty(route))

    // Validation ------------------------------------------

    import { IFormValidationState } from '@/types/form'
    const dataKeys = Object.keys(ACCOUNT_PROFILE_INITIATE_STATE)
    const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))
        watch(
        () => props.validationError,
        (ve: ValidationError) => {
            if (!ve) return
            const invalidKeys = getInvalidKeys(ve)
            invalidKeys.forEach((k) => {
            validationState[k as string].state = true
            const message = ve.details.find((d) => d.context?.label === k)?.message
            validationState[k as string].message = message as string
            })
        }
        )
</script>
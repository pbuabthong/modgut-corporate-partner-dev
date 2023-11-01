import { ref } from 'vue'
import { ITimelineEvent } from '@/types'

export const qtnProcesses = ref<ITimelineEvent[]>([
  {
    title: 'qtn.label.section_1',
    subtitle: 'qtn.sub_label.section_1',
    icon: 'fa-solid fa-id-card-clip',
    isLink: true,
  },
  {
    title: 'qtn.label.section_2',
    subtitle: 'qtn.sub_label.section_2',
    icon: 'fa-solid fa-flask',
    isLink: true,
  },
  {
    title: 'qtn.label.section_3',
    subtitle: 'qtn.sub_label.section_3',
    icon: 'fa-solid fa-file-import',
    isLink: true,
  },
])

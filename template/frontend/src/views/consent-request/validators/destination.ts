import Joi from 'joi'
import { ConsentChannel } from '@/types'
import { MOBILE_REGEX } from '@/assets/default'

export function validateDestination(destination: string, channel: ConsentChannel) {
  switch (channel) {
    case 'mobile':
      return Joi.string().regex(MOBILE_REGEX).required().validate(destination)
    case 'email':
      return Joi.string().email({ tlds: false }).required().validate(destination)
  }
}

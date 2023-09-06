import Joi from 'joi'
import { ConsentChannel } from '@/types'

export function validateDestination(destination: string, channel: ConsentChannel) {
  switch (channel) {
    case 'mobile':
      return Joi.string()
        .regex(/^([0-9]+(-[0-9]+)+)/)
        .required()
        .validate(destination)
    case 'email':
      return Joi.string().email({ tlds: false }).required().validate(destination)
  }
}

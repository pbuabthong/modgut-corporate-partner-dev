interface SeparatedName {
  firstname: string
  middlename: string
  lastname: string
  [key: string]: any
}

export function getFullname(customer: SeparatedName) {
  return `${customer.firstname} ${customer.middlename} ${customer.lastname}`
}

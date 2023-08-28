import { ICustomer } from "@/types/data";

export function getCustomerFullname(customer: ICustomer) {
  return `${customer.firstname} ${customer.middlename} ${customer.lastname}`;
}
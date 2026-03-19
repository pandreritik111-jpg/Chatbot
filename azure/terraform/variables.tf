variable "location" {
  description = "Azure region"
  default     = "Australia East"
}
 
variable "vm_name" {
  description = "Name of the VM"
}
 
variable "private_ip" {
  description = "Private IP (leave blank for dynamic)"
  default     = ""
}
 
variable "admin_username" {
  description = "Admin username"
}
 
variable "admin_password" {
  description = "Admin password"
  sensitive   = true
}

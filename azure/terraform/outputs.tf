output "vm_id" {
  value = azurerm_windows_virtual_machine.vm.id
}
 
output "private_ip" {
  value = azurerm_network_interface.nic.ip_configuration[0].private_ip_address
}

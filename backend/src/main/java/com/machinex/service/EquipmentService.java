package com.machinex.service;

import java.util.List;
import java.util.Optional;

import org.springframework.stereotype.Service;

import com.machinex.model.Equipment;
import com.machinex.repository.EquipmentRepository;

@Service
public class EquipmentService {

    private final EquipmentRepository equipmentRepository;

    public EquipmentService(EquipmentRepository equipmentRepository) {
        this.equipmentRepository = equipmentRepository;
    }

    public Equipment addEquipment(Equipment equipment) {
        return equipmentRepository.save(equipment);
    }

    public List<Equipment> getAllEquipment() {
        return equipmentRepository.findAll();
    }

    public Optional<Equipment> getEquipmentById(Long id) {
        return equipmentRepository.findById(id);
    }

    public Equipment updateEquipment(Long id, Equipment updatedEquipment) {
        Equipment equipment = equipmentRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Equipment not found"));

        equipment.setEquipmentName(updatedEquipment.getEquipmentName());
        equipment.setEquipmentCode(updatedEquipment.getEquipmentCode());
        equipment.setManufacturer(updatedEquipment.getManufacturer());
        equipment.setModelNumber(updatedEquipment.getModelNumber());
        equipment.setLocation(updatedEquipment.getLocation());
        equipment.setStatus(updatedEquipment.getStatus());

        return equipmentRepository.save(equipment);
    }

    public void deleteEquipment(Long id) {
        equipmentRepository.deleteById(id);
    }
}

package com.machinex.controller;

import java.util.Map;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.machinex.model.Equipment;
import com.machinex.service.AIIntegrationService;
import com.machinex.service.EquipmentService;

@RestController
@RequestMapping("/api/ai")
@CrossOrigin(origins = "http://localhost:5173")
public class AIController {

    private final AIIntegrationService aiService;
    private final EquipmentService equipmentService;

    public AIController(
            AIIntegrationService aiService,
            EquipmentService equipmentService) {
        this.aiService = aiService;
        this.equipmentService = equipmentService;
    }

    @PostMapping("/ask/{equipmentId}")
    public ResponseEntity<?> askAI(
            @PathVariable Long equipmentId,
            @RequestBody Map<String, String> request) {

        String question = request.get("question");

        if (question == null || question.isBlank()) {
            return ResponseEntity.badRequest()
                    .body(Map.of("error", "Question cannot be empty"));
        }

        Equipment equipment = equipmentService
                .getEquipmentById(equipmentId)
                .orElse(null);

        if (equipment == null) {
            return ResponseEntity.notFound().build();
        }

        return ResponseEntity.ok(
                aiService.askAI(question, equipment)
        );
    }
}
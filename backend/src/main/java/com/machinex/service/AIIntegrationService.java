package com.machinex.service;

import java.util.HashMap;
import java.util.Map;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import com.machinex.model.Equipment;

@Service
public class AIIntegrationService {

    @Value("${ai.service.url}")
    private String aiServiceUrl;

    private final RestTemplate restTemplate = new RestTemplate();

    public Map askAI(String question, Equipment equipment) {

        String url = aiServiceUrl + "/api/rag/ask";

        Map<String, Object> request = new HashMap<>();

        request.put("question", question);
        request.put("top_k", 3);
        request.put("equipment_name", equipment.getEquipmentName());
        request.put("manufacturer", equipment.getManufacturer());
        request.put("model_number", equipment.getModelNumber());

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);

        HttpEntity<Map<String, Object>> entity =
                new HttpEntity<>(request, headers);

        ResponseEntity<Map> response = restTemplate.exchange(
                url,
                org.springframework.http.HttpMethod.POST,
                entity,
                Map.class
        );

        return response.getBody();
    }
}
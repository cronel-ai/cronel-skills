d=src/main/java/com/example/shop; mkdir -p $d src/test/java/com/example/shop
cat > build.gradle.kts <<'P'
plugins {
    java
    id("org.springframework.boot") version "4.2.1"
    id("io.spring.dependency-management") version "1.1.7"
}

java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }

repositories { mavenCentral() }

dependencies {
    implementation("org.springframework.boot:spring-boot-starter-webmvc")
    testImplementation("org.springframework.boot:spring-boot-starter-webmvc-test")
}

tasks.test { useJUnitPlatform() }
P
printf 'package com.example.shop;\n\nimport org.springframework.boot.SpringApplication;\nimport org.springframework.boot.autoconfigure.SpringBootApplication;\n\n@SpringBootApplication\npublic class ShopApplication {\n    public static void main(String[] args) {\n        SpringApplication.run(ShopApplication.class, args);\n    }\n}\n' > $d/ShopApplication.java
printf 'package com.example.shop;\n\npublic record Order(long id, String customer) {}\n' > $d/Order.java
printf 'package com.example.shop;\n\nimport java.util.Optional;\nimport org.springframework.stereotype.Service;\n\n@Service\npublic class OrderService {\n    public Optional<Order> find(long id) {\n        return Optional.empty();\n    }\n}\n' > $d/OrderService.java
cat > $d/OrderController.java <<'P'
package com.example.shop;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;

@RestController
class OrderController {
    private final OrderService orders;

    OrderController(OrderService orders) {
        this.orders = orders;
    }

    @GetMapping("/orders/{id}")
    ResponseEntity<Order> one(@PathVariable long id) {
        return ResponseEntity.of(orders.find(id));
    }
}
P

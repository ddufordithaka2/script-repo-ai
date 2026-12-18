package com.example.SpringBoot;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.domain.EntityScan;
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;

@SpringBootApplication
@EnableJpaRepositories("com.example.persistence.repo")
@EntityScan("com.example.persistence.model")
public class YourMainClass {
	public static void main(String[] args) {
		SpringApplication.run(YourMainClass.class, args);
	}
}
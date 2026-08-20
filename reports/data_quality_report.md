# Nexora Data Quality & Cleaning Audit Report

**Execution Date**: 2026-08-20 11:59:42

## 1. Customers Table Audit
- **Initial Rows**: 5,510
- **Duplicates Removed**: 10
- **Missing Value Imputations**: 30 missing ages imputed with group median
- **Final Clean Rows**: 5,500

## 2. Products Table Audit
- **Initial Rows**: 34
- **Category Standardizations**: Standardized casing across all categories and subcategories
- **Invalid Prices Detected**: 0
- **Final Clean Rows**: 34

## 3. Orders Table Audit
- **Initial Rows**: 30,000
- **Duplicates Removed**: 0
- **Final Clean Rows**: 30,000

## 4. Order Items Table Audit
- **Initial Rows**: 72,893
- **Negative Quantities Filtered**: 5
- **Negative Prices Filtered**: 5
- **Total Invalid Records Removed**: 10
- **Final Clean Rows**: 72,883

## 5. Returns & Marketing Table Audit
- **Returns Clean Rows**: 6,711
- **Marketing Clean Rows**: 48

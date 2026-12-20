---
title: Java基础面试重点
type: concept
tags: [Java, 校招, 面试, 集合, 面向对象]
sources:
  - 面试八股文系列（interview-guide）
---

# Java基础面试重点

## 一句话定义

Java 基础面试考的是**语言语义、面向对象、集合和异常**这几块的基本功；其中集合（尤其是 `HashMap`）是校招后端最高频的深挖区。

## 详细说明

### 高频题单

1. Java 语言的特点；如果简历写了 C++，可能追问 Java 与 C++ 的区别。⭐⭐
2. JDK、JRE、JVM 的关系。⭐⭐⭐
3. 为什么说 Java “解释与编译并存”。⭐⭐
4. Java 基本类型有哪几种、各占多少位。⭐⭐
5. 泛型与类型擦除。⭐⭐⭐
6. `==` 与 `equals()` 的区别。⭐⭐⭐
7. `hashCode()` 与 `equals()` 的关系；为什么重写 `equals()` 通常要重写 `hashCode()`。⭐⭐⭐⭐
8. 重载与重写的区别。⭐⭐⭐⭐
9. 深拷贝与浅拷贝。⭐
10. 面向对象与面向过程的区别。⭐⭐⭐
11. 成员变量与局部变量的区别。⭐⭐⭐
12. 面向对象三大特性：封装、继承、多态。⭐⭐⭐⭐
13. `String`、`StringBuilder`、`StringBuffer` 的区别。⭐⭐⭐⭐
14. Java 异常体系；可检查异常与不可检查异常；异常捕获与抛出代码。⭐⭐⭐
15. 序列化与反序列化。⭐⭐
16. 反射是什么、优缺点、应用场景。⭐⭐
17. `List`、`Set`、`Map` 的区别。⭐⭐
18. `ArrayList` 与 `LinkedList` 的区别。⭐⭐⭐⭐
19. `HashSet`、`LinkedHashSet`、`TreeSet` 的异同。⭐⭐⭐
20. `HashMap` 多线程操作导致死循环的原因；JDK 8 之后是否解决；为什么仍不建议并发使用。⭐⭐⭐
21. `HashMap` 的长度为什么是 2 的幂次方。⭐⭐⭐
22. `HashMap`、`Hashtable`、`ConcurrentHashMap` 的区别。⭐⭐⭐⭐⭐

### 答题主线

#### 集合

- `ArrayList`：动态数组，随机访问 O(1)，中间插入/删除 O(n)，扩容通常按 1.5 倍增长。
- `LinkedList`：双向链表，头尾插入/删除 O(1)，随机访问 O(n)，额外指针带来内存开销。
- `HashMap`：数组 + 链表 + 红黑树（JDK 8）；默认负载因子 0.75；链表长度达到 8 且容量达到 64 时树化；扩容为 2 倍。
- `ConcurrentHashMap`：JDK 7 用分段锁，JDK 8 用 CAS + `synchronized` 锁桶头；并发场景优先用它，不用 `Hashtable`。

#### `equals` 与 `hashCode`

- 契约：`equals` 相等，`hashCode` 必须相等；`hashCode` 相等，`equals` 不一定相等。
- 只重写 `equals` 不重写 `hashCode`，会导致对象在 `HashMap`/`HashSet` 中找不到或重复存储。

#### 异常

- `Throwable` 分 `Error` 与 `Exception`；`Exception` 分可检查异常和运行时异常。
- 可检查异常必须显式捕获或声明抛出；运行时异常通常由程序逻辑错误导致。
- 答题时最好能写出 `try-catch-finally` 或 `try-with-resources` 的代码。

### 系统学习路径

1. 语言基础：数据类型、变量、运算符、条件、循环、函数。
2. 面向对象：类与对象、封装、继承、多态、重载、重写。
3. 常用类：`String`、包装类、日期时间、异常。
4. 集合：`List`、`Set`、`Map`、队列，重点看实现原理和复杂度。
5. 进阶：泛型、反射、注解、动态代理、类加载，能结合 Spring 讲更好。

### 资料

- [JavaGuide](https://github.com/Snailclimb/JavaGuide)：适合系统过一遍 Java 基础和集合。
- 《Java 编程的逻辑》：适合基础薄弱时补语言和面向对象。
- Java 基础视频课程：适合需要跟着敲代码的人，选择时注意版本。

## 相关概念

- [[Java并发面试重点]]
- [[JVM面试重点]]
- [[校招面试八股文]]
- [[校招后端面试准备路线]]

## 出现的来源

- [[面试八股文系列（interview-guide）]]

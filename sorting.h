#pragma once
#include<stdio.h>
#include<stdlib.h>
#include<iostream>
using namespace std;
const int defaultsize= 100;
typedef struct {
	int k;
	char otherdata;
}Element;
typedef struct {
	Element *r;
	int length;
	int contain;
}Sqlist;
Sqlist* initsqlist(int contain);
void input(Sqlist& l);
void  printlist(Sqlist* list);
void insertsort(Sqlist& l);
bool ifsorted(Sqlist& l);
int partition(Sqlist& l, int low, int high);
void quicksort(Sqlist& l,int low,int high);
void heapajust(Sqlist& l, int s, int m);
void create(Sqlist& l);
void heapsort(Sqlist& l);
void top5(Sqlist& l);
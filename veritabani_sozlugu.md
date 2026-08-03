# 📑 STAJ_YENİ VERİTABANI VERİ SÖZLÜĞÜ

**Toplam Tablo Sayısı:** 34

---

## 📌 Tablo: `cdcity` (Kayıt Sayısı: 5)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `citycode` | character varying | NO |
| `statecode` | character varying | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdcitydesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `citycode` | character varying | NO |
| `langcode` | character varying | NO |
| `citydescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdcolordesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `colorcode` | character varying | NO |
| `langcode` | character varying | NO |
| `colordescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdcostofgoodssoldperiod` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `companycode` | smallint | NO |
| `costofgoodssoldperiodcode` | character varying | NO |
| `enddate` | timestamp without time zone | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdcountrydesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `countrycode` | character varying | NO |
| `langcode` | character varying | NO |
| `countrydescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdcurracc` (Kayıt Sayısı: 20)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `companycode` | smallint | NO |
| `officecode` | character varying | NO |
| `titlecode` | character varying | NO |
| `firstname` | character varying | NO |
| `patronym` | character varying | NO |
| `lastname` | character varying | NO |
| `firstlastname` | character varying | YES |
| `fullname` | character varying | YES |
| `isindividualacc` | boolean | NO |
| `taxofficecode` | character varying | NO |
| `taxnumber` | character varying | NO |
| `identitynum` | character varying | NO |
| `mersisnum` | character varying | NO |
| `issubjecttoeinvoice` | boolean | NO |
| `issubjecttoeshipment` | boolean | NO |
| `isarrangecommercialinvoice` | boolean | NO |
| `agreementdate` | date | NO |
| `paymentterm` | smallint | NO |
| `duedateformulacode` | character varying | NO |
| `usemanufacturing` | boolean | NO |
| `permitcreditbalance` | boolean | NO |
| `datalanguagecode` | character varying | NO |
| `currencycode` | character varying | NO |
| `creditlimit` | numeric | NO |
| `exchangetypecode` | smallint | NO |
| `allowonlyselectedcurrency` | boolean | NO |
| `isvip` | boolean | NO |
| `issendadvertsms` | boolean | NO |
| `issendadvertmail` | boolean | NO |
| `customertypecode` | smallint | NO |
| `vendortypecode` | smallint | NO |
| `storehierarchyid` | integer | NO |
| `customerdiscountgrcode` | character varying | NO |
| `customermarkupgrcode` | character varying | NO |
| `curracclotgrcode` | character varying | NO |
| `customerpaymentplangrcode` | character varying | NO |
| `retailsalepricegroupcode` | character varying | NO |
| `wholesalepricegroupcode` | character varying | NO |
| `promotiongroupcode` | character varying | NO |
| `saleschannelcode` | character varying | NO |
| `barcodetypecode` | character varying | NO |
| `costcentercode` | character varying | NO |
| `gltypecode` | character varying | NO |
| `customerasnnumberisrequiredforshipments` | boolean | NO |
| `bankcode` | character varying | NO |
| `bankbranchcode` | character varying | NO |
| `bankacctypecode` | smallint | NO |
| `iban` | character varying | NO |
| `swiftcode` | character varying | NO |
| `bankaccno` | character varying | NO |
| `minbalance` | numeric | NO |
| `usebankacconstore` | boolean | NO |
| `accountopeningdate` | date | NO |
| `accountclosingdate` | date | NO |
| `einvoiceconfirmationruleid` | uuid | YES |
| `purchaserequisitionrequired` | boolean | NO |
| `usedbsintegration` | boolean | NO |
| `dbsaccountcode` | character varying | NO |
| `isblocked` | boolean | NO |
| `islocked` | boolean | NO |
| `lockeddate` | date | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |
| `useserialnumbertracking` | boolean | NO |
| `einvoicestartdate` | date | NO |
| `eshipmentstartdate` | date | NO |
| `vendorpaymentplangrcode` | character varying | NO |
| `eraid` | uuid | YES |
| `eraupdateddate` | timestamp without time zone | NO |

---

## 📌 Tablo: `cdcurraccattributedesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `curracctypecode` | smallint | NO |
| `attributetypecode` | smallint | NO |
| `attributecode` | character varying | NO |
| `langcode` | character varying | NO |
| `attributedescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdcurraccdesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `langcode` | character varying | NO |
| `curraccdescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cddistrict` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `districtcode` | character varying | NO |
| `citycode` | character varying | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cddistrictdesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `districtcode` | character varying | NO |
| `langcode` | character varying | NO |
| `districtdescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cditem` (Kayıt Sayısı: 14)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `itemtypecode` | smallint | NO |
| `itemcode` | character varying | NO |
| `itemdimtypecode` | smallint | NO |
| `producttypecode` | smallint | NO |
| `producthierarchyid` | integer | NO |
| `unitofmeasurecode1` | character varying | NO |
| `unitofmeasurecode2` | character varying | NO |
| `unitconvertrate` | real | NO |
| `unitconvertratenotfixed` | boolean | NO |
| `useroll` | boolean | NO |
| `usebatch` | boolean | NO |
| `useinternet` | boolean | NO |
| `usepos` | boolean | NO |
| `usestore` | boolean | NO |
| `enablepartnercompanies` | boolean | NO |
| `usemanufacturing` | boolean | NO |
| `useserialnumber` | boolean | NO |
| `generateserialnumber` | boolean | NO |
| `generateopticaldatamatrixcode` | boolean | NO |
| `byweight` | boolean | NO |
| `supplyperiod` | smallint | NO |
| `guaranteeperiod` | smallint | NO |
| `shelflife` | smallint | NO |
| `orderleadtime` | integer | NO |
| `itemaccountgrcode` | character varying | NO |
| `itemtaxgrcode` | character varying | NO |
| `itempaymentplangrcode` | character varying | NO |
| `itemdiscountgrcode` | character varying | NO |
| `itemvendorgrcode` | character varying | NO |
| `promotiongroupcode` | character varying | NO |
| `promotiongroupcode2` | character varying | NO |
| `productcollectiongrcode` | integer | NO |
| `storepricelevelcode` | smallint | NO |
| `perceptionoffashioncode` | smallint | NO |
| `commercialrolecode` | smallint | NO |
| `storecapacitylevelcode` | character varying | NO |
| `customstariffnumbercode` | character varying | NO |
| `isfixedexpense` | boolean | NO |
| `bomentitycode` | character varying | NO |
| `maxcreditcardinstallmentcount` | smallint | NO |
| `igacommissiongroup` | character varying | NO |
| `unifreecommissiongroup` | character varying | NO |
| `customsproductgroupcode` | smallint | NO |
| `companycode` | smallint | NO |
| `isblocked` | boolean | NO |
| `islocked` | boolean | NO |
| `lockeddate` | date | NO |
| `issalesorderclosed` | smallint | NO |
| `isstoreorderclosed` | boolean | NO |
| `ispurchaseorderclosed` | boolean | NO |
| `issubsequentdeliveryforr` | smallint | NO |
| `issubsequentdeliveryforri` | smallint | NO |
| `isutsdeclarateditem` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |
| `eraid` | uuid | YES |
| `eraupdateddate` | timestamp without time zone | NO |
| `isitsdeclarateditem` | boolean | NO |

---

## 📌 Tablo: `cditemattributedesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `itemtypecode` | smallint | NO |
| `attributetypecode` | smallint | NO |
| `attributecode` | character varying | NO |
| `langcode` | character varying | NO |
| `attributedescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cditemdesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `itemtypecode` | smallint | NO |
| `itemcode` | character varying | NO |
| `langcode` | character varying | NO |
| `itemdescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdoffice` (Kayıt Sayısı: 1)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `officecode` | character varying | NO |
| `companycode` | smallint | NO |
| `isexecutiveoffice` | boolean | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdofficedesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `officecode` | character varying | NO |
| `langcode` | character varying | NO |
| `officedescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdpaymentplan` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `paymentplancode` | character varying | NO |
| `paymentpercentage` | real | NO |
| `installmentcount` | smallint | NO |
| `forcreditcardplan` | boolean | NO |
| `duedateformulacode` | character varying | NO |
| `duedate` | date | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |
| `usedeviceintegrationinstallments` | boolean | NO |
| `availableinstallments` | character varying | NO |
| `likecashinstallments` | character varying | NO |
| `adddownpaymenttopaymentplaninstallment` | boolean | NO |

---

## 📌 Tablo: `cdpaymentplandesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `paymentplancode` | character varying | NO |
| `langcode` | character varying | NO |
| `paymentplandescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdpricegroup` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `pricegroupcode` | character varying | NO |
| `defaultcurrencycode` | character varying | NO |
| `istaxincluded` | boolean | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdpricegroupdesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `pricegroupcode` | character varying | NO |
| `langcode` | character varying | NO |
| `pricegroupdescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdsalesperson` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `salespersoncode` | character varying | NO |
| `firstname` | character varying | NO |
| `lastname` | character varying | NO |
| `firstlastname` | character varying | YES |
| `email` | character varying | NO |
| `signoff` | boolean | NO |
| `salespersonteamcode` | character varying | NO |
| `salespersontypecode` | character varying | NO |
| `issalespersonteamleader` | boolean | NO |
| `isworkonwholesale` | boolean | NO |
| `isworkonretail` | boolean | NO |
| `dailysalesincentiverate` | real | NO |
| `weekendsalesincentiverate` | real | NO |
| `extrasalesincentiverate1` | real | NO |
| `extrasalesincentiverate2` | real | NO |
| `extrasalesincentiverate3` | real | NO |
| `officecode` | character varying | NO |
| `storetypecode` | smallint | NO |
| `storecode` | character varying | NO |
| `employeetypecode` | smallint | NO |
| `employeecode` | character varying | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdstate` (Kayıt Sayısı: 1)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `statecode` | character varying | NO |
| `countrycode` | character varying | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdstatedesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `statecode` | character varying | NO |
| `langcode` | character varying | NO |
| `statedescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `cdwarehouse` (Kayıt Sayısı: 1)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `warehousecode` | character varying | NO |
| `warehouseownercode` | smallint | NO |
| `warehousetypecode` | smallint | NO |
| `warehousecategorycode` | character varying | NO |
| `officecode` | character varying | NO |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `subcurraccid` | uuid | YES |
| `permitnegativestock` | boolean | NO |
| `warnnegativestock` | boolean | NO |
| `controlstocklevel` | boolean | NO |
| `warnstocklevelrate` | boolean | NO |
| `totalarea` | real | NO |
| `warehousewidth` | real | NO |
| `warehouselength` | real | NO |
| `warehouseheight` | real | NO |
| `urnaddress` | character varying | NO |
| `usesection` | boolean | NO |
| `permitretailsubsequentdelivery` | boolean | NO |
| `isdefault` | boolean | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |
| `eshipmenturnaddress` | character varying | NO |

---

## 📌 Tablo: `cdwarehousedesc` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `warehousecode` | character varying | NO |
| `langcode` | character varying | NO |
| `warehousedescription` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `dfmonthlyturnovertarget` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `companycode` | smallint | NO |
| `officecode` | character varying | NO |
| `storetypecode` | smallint | NO |
| `storecode` | character varying | NO |
| `turnovertargettypecode` | character varying | NO |
| `validyear` | smallint | NO |
| `validmonth` | smallint | NO |
| `currencycode` | character varying | NO |
| `turnovertarget` | numeric | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `dfstoretotaldiscountauthority` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `storecurracccode` | character varying | NO |
| `discountreasoncode` | smallint | NO |
| `totalmaxdiscountrate` | real | NO |
| `authoritymethod` | smallint | NO |
| `discountpassword` | character varying | NO |
| `phonenumberforsms` | character | NO |
| `contactfirstlastname` | character varying | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `pramountrulebracket` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `amountrulecode` | character varying | NO |
| `minamountbracket` | numeric | NO |
| `discountrate` | real | NO |
| `discountamount` | numeric | NO |
| `point` | numeric | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `prcurracccommunication` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `communicationid` | uuid | NO |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `subcurraccid` | uuid | YES |
| `contactid` | uuid | YES |
| `communicationtypecode` | character varying | NO |
| `commaddress` | character varying | NO |
| `cansendadvert` | boolean | NO |
| `formnumber` | character varying | NO |
| `isconfirmed` | boolean | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `eraid` | uuid | YES |
| `eraupdateddate` | timestamp without time zone | NO |

---

## 📌 Tablo: `prcurraccpersonalinfo` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `personalinfoid` | uuid | NO |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `contactid` | uuid | YES |
| `gendercode` | smallint | NO |
| `ismarried` | boolean | NO |
| `marrieddate` | date | NO |
| `birthdate` | date | NO |
| `birthplace` | character varying | NO |
| `nationality` | character varying | NO |
| `passportnum` | character varying | NO |
| `passportissuedate` | date | NO |
| `identitycardnum` | character varying | NO |
| `mothername` | character varying | NO |
| `fathername` | character varying | NO |
| `registeredcitycode` | character varying | NO |
| `registereddistrictcode` | character varying | NO |
| `registeredtown` | character varying | NO |
| `registeredfilenum` | character varying | NO |
| `registeredfamilynum` | integer | NO |
| `registerednum` | integer | NO |
| `registeredrecordnum` | integer | NO |
| `maidenname` | character varying | NO |
| `sgkrecourselastname` | character varying | NO |
| `drivinglicencetype` | character varying | NO |
| `drivinglicencetypenum` | character varying | NO |
| `currencycode` | character varying | NO |
| `monthlyincome` | numeric | NO |
| `socialinsurancenumber` | character varying | NO |
| `issmoker` | boolean | NO |
| `handicaptypecode` | character varying | NO |
| `recidivisttypecode` | character varying | NO |
| `maladytypecode` | character varying | NO |
| `bloodtypecode` | character varying | NO |
| `militaryservicestatuscode` | character varying | NO |
| `militaryservicefinisheddate` | date | NO |
| `militaryexcusereason` | character varying | NO |
| `militaryservicedelayyear` | smallint | NO |
| `primaryschool` | character varying | NO |
| `primaryschoolfinisheddate` | date | NO |
| `highschool` | character varying | NO |
| `highschoolfinisheddate` | date | NO |
| `avaibletoworkonassignmentabroad` | boolean | NO |
| `avaibletotravelforthebusiness` | boolean | NO |
| `benefitbyagi` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `iseducationinprogress` | boolean | NO |
| `educationstatuscode` | smallint | NO |

---

## 📌 Tablo: `prcurraccpostaladdress` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `postaladdressid` | uuid | NO |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `subcurraccid` | uuid | YES |
| `contactid` | uuid | YES |
| `addresstypecode` | character varying | NO |
| `addressid` | bigint | NO |
| `address` | character varying | NO |
| `sitename` | character varying | NO |
| `buildingname` | character varying | NO |
| `buildingnum` | character varying | NO |
| `floornum` | smallint | NO |
| `doornum` | smallint | NO |
| `quartercode` | integer | NO |
| `quartername` | character varying | NO |
| `boulevard` | character varying | NO |
| `streetcode` | integer | NO |
| `street` | character varying | NO |
| `road` | character varying | NO |
| `countrycode` | character varying | NO |
| `statecode` | character varying | NO |
| `citycode` | character varying | NO |
| `districtcode` | character varying | NO |
| `zipcode` | character varying | NO |
| `drivingdirections` | character varying | NO |
| `taxofficecode` | character varying | NO |
| `taxnumber` | character varying | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `eraid` | uuid | YES |
| `eraupdateddate` | timestamp without time zone | NO |

---

## 📌 Tablo: `pritembarcode` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `barcode` | character varying | NO |
| `barcodetypecode` | character varying | NO |
| `itemtypecode` | smallint | NO |
| `itemcode` | character varying | NO |
| `colorcode` | character varying | NO |
| `itemdim1code` | character varying | NO |
| `itemdim2code` | character varying | NO |
| `itemdim3code` | character varying | NO |
| `unitofmeasurecode` | character varying | NO |
| `qty` | double precision | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |
| `eraid` | uuid | YES |
| `eraupdateddate` | timestamp without time zone | NO |

---

## 📌 Tablo: `pritembaseprice` (Kayıt Sayısı: 0)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `itemtypecode` | smallint | NO |
| `itemcode` | character varying | NO |
| `countrycode` | character varying | NO |
| `seasoncode` | character varying | NO |
| `basepricecode` | smallint | NO |
| `pricedate` | date | NO |
| `currencycode` | character varying | NO |
| `price` | numeric | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |

---

## 📌 Tablo: `pritemvariant` (Kayıt Sayısı: 28)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `itemtypecode` | smallint | NO |
| `itemcode` | character varying | NO |
| `colorcode` | character varying | NO |
| `itemdim1code` | character varying | NO |
| `itemdim2code` | character varying | NO |
| `itemdim3code` | character varying | NO |
| `plu` | bigint | NO |
| `useinternet` | boolean | NO |
| `issalesorderclosed` | smallint | NO |
| `isstoreorderclosed` | boolean | NO |
| `ispurchaseorderclosed` | boolean | NO |
| `islocked` | boolean | NO |
| `isblocked` | boolean | NO |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `rowguid` | uuid | NO |
| `eraid` | uuid | YES |
| `eraupdateddate` | timestamp without time zone | NO |

---

## 📌 Tablo: `trstock` (Kayıt Sayısı: 50)
| Sütun Adı | Veri Tipi | Null Olabilir mi? |
| :--- | :--- | :--- |
| `stockid` | uuid | NO |
| `transtypecode` | smallint | NO |
| `processcode` | character varying | NO |
| `innerprocesscode` | character varying | NO |
| `isreturn` | boolean | NO |
| `documentdate` | date | NO |
| `documenttime` | time without time zone | NO |
| `documentnumber` | character varying | NO |
| `operationdate` | date | NO |
| `operationtime` | time without time zone | NO |
| `itemtypecode` | smallint | NO |
| `itemcode` | character varying | NO |
| `colorcode` | character varying | NO |
| `itemdim1code` | character varying | NO |
| `itemdim2code` | character varying | NO |
| `itemdim3code` | character varying | NO |
| `batchcode` | character varying | YES |
| `curracctypecode` | smallint | NO |
| `curracccode` | character varying | NO |
| `subcurraccid` | uuid | YES |
| `companycode` | smallint | NO |
| `officecode` | character varying | NO |
| `storetypecode` | smallint | NO |
| `storecode` | character varying | NO |
| `warehousecode` | character varying | NO |
| `sectioncode` | character varying | YES |
| `in_qty1` | double precision | NO |
| `in_qty2` | double precision | NO |
| `out_qty1` | double precision | NO |
| `out_qty2` | double precision | NO |
| `fromofficecode` | character varying | NO |
| `fromstoretypecode` | smallint | NO |
| `fromstorecode` | character varying | NO |
| `fromwarehousecode` | character varying | NO |
| `linedescription` | text | NO |
| `manufacturedate` | date | YES |
| `localcurrencycode` | character varying | NO |
| `doccurrencycode` | character varying | NO |
| `applicationcode` | character varying | NO |
| `applicationid` | uuid | YES |
| `createdusername` | character varying | NO |
| `createddate` | timestamp without time zone | NO |
| `lastupdatedusername` | character varying | NO |
| `lastupdateddate` | timestamp without time zone | NO |
| `expirydate` | date | YES |

---


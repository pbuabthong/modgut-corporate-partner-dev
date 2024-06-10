<template>
  <div v-if="props.consentPlainText == 'en'" class="tw-leading-loose">
    <div>
      <p class="tw-text-center tw-font-bold tw-text-base">
        Letter of Consent to Register a Customer Account of a Minor with a New Partner
      </p>
    </div>

    <div class="tw-overflow-hidden tw-my-6 tw-flex tw-justify-end">
      <p>Date</p>
      <p class="tw-w-1/3">
        _________________________________________________________________________________________________
      </p>
    </div>

    <div class="md:tw-flex">
      <div class="tw-flex md:tw-w-1/2">
        <p class="tw-whitespace-nowrap">I,&nbsp;</p>
        <p class="tw-overflow-hidden">
          _________________________________________________________________________________________________
        </p>
        <p>,</p>
      </div>

      <div class="tw-overflow-hidden">
        <div class="md:tw-whitespace-nowrap tw-inline">
          <p class="tw-relative">
            <span class="tw-hidden md:tw-inline">&nbsp;</span>with the identity card number/
            passport number<span class="tw-inline"
              ><span class="tw-bg-white tw-inline-block tw-text-right tw-absolute tw-right-0"
                >,</span
              ><span class="tw-w-4/5 tw-inline-block"
                >_________________________________________________________________________________________________</span
              ></span
            >
          </p>
        </div>
      </div>
    </div>

    <div class="md:tw-flex">
      <div class="tw-overflow-hidden">
        <div class="md:tw-whitespace-nowrap tw-inline">
          <p class="tw-relative">
            am the legal guardian of the minor named<span class="tw-inline"
              ><span
                class="tw-bg-white tw-inline-block tw-text-right tw-absolute tw-right-0 tw-bottom-0"
                >,</span
              ><span class="tw-w-4/5 tw-inline-block"
                >_________________________________________________________________________________________________</span
              ></span
            >
          </p>
        </div>
      </div>

      <div class="tw-overflow-hidden">
        <div class="md:tw-whitespace-nowrap tw-inline">
          <p class="tw-relative">
            <span class="tw-hidden md:tw-inline">&nbsp;</span>born on<span class="tw-inline"
              ><span class="tw-bg-white tw-inline-block tw-text-right tw-absolute tw-right-0"
                >,</span
              ><span class="tw-w-4/5 tw-inline-block"
                >_________________________________________________________________________________________________</span
              ></span
            >
          </p>
        </div>
      </div>
    </div>

    <div>
      <p>
        who is under my protection. As my minor has previously utilized the gut microbiome test
        services from Mod Gut Co., Ltd. (hereinafter referred to as “the Company”) and/or the gut
        microbiome test service distributors of the Company, who are partners, including their
        affiliates (hereinafter referred to as “Partners”.)
      </p>
    </div>

    <div class="tw-my-3 tw-font-medium">
      <div class="md:tw-flex">
        <div class="tw-overflow-hidden">
          <div class="md:tw-whitespace-nowrap tw-inline">
            <p class="tw-relative">
              I allow access to my minor’s personal information and give consent to register his/her
              customer account with a new partner,<span class="tw-inline"
                ><span class="tw-w-4/5 tw-inline-block"
                  >&nbsp;_________________________________________________________________________________________________</span
                ></span
              >
            </p>
          </div>
        </div>
      </div>

      <div><p>so that my minor can benefit from the gut microbiome test services.</p></div>
    </div>

    <div class="tw-my-3">
      <p>
        I retain the right to complain if I am not treated precisely as stated in this consent
        letter. I can do this by contacting Customer Service at Mod Gut Co., Ltd., located at
        Knowledge Xchange (KX) 110/1 Room 1423, 14th floor, Krung Thonburi Road, Bang Lam Phu Lang,
        Khlong San, Bangkok 10600 Thailand, via email: customerservice@modgut.com, or by Telephone:
        +66 64 045 9994.
      </p>
    </div>

    <div class="tw-mt-2 tw-mb-6">
      <p>I affirm that I have read and fully understood the statement above before consenting.</p>
    </div>

    <div class="tw-flex tw-justify-end tw-mt-6">
      <div class="tw-w-4/5 md:tw-w-1/4 tw-flex">
        <p>Signature</p>
        <div class="tw-overflow-hidden">
          <p>
            _________________________________________________________________________________________________
          </p>
        </div>
      </div>
    </div>
    <div class="tw-flex tw-justify-end tw-mb-6">
      <div class="tw-w-4/5 md:tw-w-1/4 tw-flex tw-justify-center">
        <p>(Legal Representative of the Minor)</p>
      </div>
    </div>
  </div>

  <div v-else-if="props.consentPlainText == 'th'" class="tw-leading-loose">
    <div>
      <p class="tw-text-center tw-font-bold tw-text-base">
        หนังสือยินยอมให้ลงทะเบียนบัญชีลูกค้าของผู้เยาว์กับผู้ให้บริการรายใหม่
      </p>
    </div>

    <div class="tw-overflow-hidden tw-my-6 tw-flex tw-justify-end">
      <p>วันที่</p>
      <p class="tw-w-1/3">
        _________________________________________________________________________________________________
      </p>
    </div>

    <div class="md:tw-flex">
      <div class="tw-flex md:tw-w-1/2">
        <p>ข้าพเจ้า</p>
        <p class="tw-overflow-hidden">
          _________________________________________________________________________________________________
        </p>
      </div>
      <div class="tw-flex md:tw-w-1/2">
        <p class="tw-whitespace-nowrap">เลขประจำตัวประชาชน</p>
        <p class="tw-overflow-hidden">
          _________________________________________________________________________________________________
        </p>
      </div>
    </div>

    <div>
      <p>ซึ่งเป็นผู้แทนโดยชอบธรรมที่มีความสัมพันธ์เป็นบิดา/มารดา/ผู้ปกครองตามกฎหมายของผู้เยาว์</p>
    </div>

    <div class="md:tw-flex">
      <div class="tw-flex md:tw-w-1/2">
        <p>ชื่อ</p>
        <p class="tw-overflow-hidden">
          _________________________________________________________________________________________________
        </p>
      </div>
      <div class="tw-flex md:tw-w-1/2">
        <p class="tw-whitespace-nowrap">เกิดวันที่</p>
        <p class="tw-overflow-hidden">
          _________________________________________________________________________________________________
        </p>
      </div>
    </div>

    <div>
      <p>
        ซึ่งอยู่ใต้อำนาจปกครองของข้าพเจ้า
        ในฐานะที่ผู้เยาว์ของข้าพเจ้าเคยรับบริการตรวจจุลินทรีย์ในลำไส้กับบริษัท มด กัต จำกัด
        (ซึ่งต่อไปนี้จะเรียกว่า “บริษัท”) และ/หรือ ผู้ให้บริการตรวจจุลินทรีย์ในลำไส้ของบริษัท
        ซึ่งเป็นพันธมิตรและเครือข่ายของบริษัท (ซึ่งต่อไปนี้จะเรียกว่า “พาร์ทเนอร์”)
      </p>
    </div>

    <div class="tw-my-3 tw-font-medium">
      <p>
        ข้าพเจ้าอนุญาตให้เข้าถึงข้อมูลส่วนบุคคลและยินยอมให้ลงทะเบียนบัญชีลูกค้าของผู้เยาว์กับพาร์ทเนอร์รายใหม่
      </p>
      <div class="md:tw-flex">
        <div class="tw-flex md:tw-w-1/2">
          <p>ชื่อ</p>
          <p class="tw-overflow-hidden">
            _________________________________________________________________________________________________
          </p>
        </div>
        <div class="tw-flex md:tw-w-1/2">
          <p>เพื่อประโยชน์ในการให้บริการตรวจจุลินทรีย์ในลำไส้ของผู้เยาว์ของข้าพเจ้า</p>
        </div>
      </div>
    </div>

    <div>
      <p>
        หากผู้เยาว์ของข้าพเจ้าไม่ได้รับการปฏิบัติตรงตามที่ได้ระบุไว้ในเอกสารนี้
        ข้าพเจ้าสามารถร้องเรียนได้ที่ ฝ่ายบริการลูกค้า บริษัท มด กัต จำกัด เลขที่ 110/1 อาคารเคเอกซ์
        ชั้น 14 ห้อง 1423 ถนนกรุงธนบุรี แขวงบางลำภูล่าง เขตคลองสาน กรุงเทพมหานคร 10600 อีเมล์
        customerservice@modgut.com โทรศัพท์ 064-045-9994
      </p>
    </div>

    <div class="tw-my-6">
      <p>
        ข้าพเจ้าได้อ่านข้อความข้างต้นแล้วมีความเข้าใจดีทุกประการก่อนลงนามให้ความยินยอมตามหนังสือฉบับนี้
      </p>
    </div>

    <div class="tw-flex tw-justify-end tw-mt-6">
      <div class="tw-w-4/5 md:tw-w-1/4 tw-flex">
        <p>ลงชื่อ</p>
        <div class="tw-overflow-hidden">
          <p>
            _________________________________________________________________________________________________
          </p>
        </div>
      </div>
    </div>
    <div class="tw-flex tw-justify-end tw-mb-6">
      <div class="tw-w-4/5 md:tw-w-1/4 tw-flex tw-justify-center">
        <p>(ผู้แทนโดยชอบธรรมของผู้เยาว์)</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const props = defineProps({
  consentPlainText: { type: String, required: true },
})
</script>
